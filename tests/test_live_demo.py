"""Unit and WebSocket end-to-end tests for Metric6D live 6DoF tracking."""

from __future__ import annotations

import json
from pathlib import Path
import struct
import sys

import cv2
from fastapi.testclient import TestClient
import numpy as np
import pytest
from scipy.spatial.transform import Rotation
import trimesh

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))
if str(REPO_ROOT / "src") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "src"))

from metric6d.demo.assets import AssetLibrary
from metric6d.demo.live_engine import (
    LiveTrackingEngine,
    compute_guide_pose,
    cv_intrinsics_to_gl_projection,
    cv_pose_to_gl_matrix,
    project_vertices_bbox_xyxy,
)
from metric6d.apps.live_demo import create_app


def test_cv_to_threejs_projection_exact_pixel_alignment() -> None:
    """Verify OpenCV -> Three.js model & projection matrices match pinhole K to < 1e-5 px."""
    w, h = 640, 480
    K = np.array([[612.5, 0.0, 329.2], [0.0, 610.8, 231.7], [0.0, 0.0, 1.0]], dtype=np.float64)
    R_cv = Rotation.from_euler("xyz", [23.5, -41.0, 17.2], degrees=True).as_matrix()
    t_cv = np.array([45.0, -30.0, 520.0], dtype=np.float64)

    M_gl = cv_pose_to_gl_matrix(R_cv, t_cv)
    assert np.linalg.det(M_gl[:3, :3]) == pytest.approx(1.0, abs=1e-6)
    P_gl = cv_intrinsics_to_gl_projection(K, w, h, near=10.0, far=20000.0)

    rng = np.random.default_rng(42)
    pts_obj = rng.uniform(-80.0, 80.0, size=(32, 3))

    # OpenCV ground-truth pixel projection
    pts_cv = pts_obj @ R_cv.T + t_cv[None, :]
    uv_cv = (pts_cv @ K.T)
    uv_cv = uv_cv[:, :2] / uv_cv[:, 2:3]

    # OpenGL/Three.js NDC projection -> screen pixels
    pts_h = np.concatenate([pts_obj, np.ones((len(pts_obj), 1))], axis=1)
    clip = (P_gl @ M_gl @ pts_h.T).T
    ndc = clip[:, :3] / clip[:, 3:4]
    u_gl = (ndc[:, 0] + 1.0) * 0.5 * w
    v_gl = (1.0 - ndc[:, 1]) * 0.5 * h

    assert np.allclose(u_gl, uv_cv[:, 0], atol=1e-5)
    assert np.allclose(v_gl, uv_cv[:, 1], atol=1e-5)
    assert np.all((ndc[:, 2] >= -1.0) & (ndc[:, 2] <= 1.0))


def test_guide_pose_and_bbox_projection() -> None:
    w, h = 640, 480
    K = np.array([[550.0, 0.0, 320.0], [0.0, 550.0, 240.0], [0.0, 0.0, 1.0]], dtype=np.float64)
    R, t = compute_guide_pose(200.0, K, w, h, yaw_deg=15.0, pitch_deg=10.0, fill_fraction=0.5)
    assert np.linalg.det(R) == pytest.approx(1.0, abs=1e-6)
    assert t[2] > 200.0
    box = trimesh.creation.box(extents=(60.0, 180.0, 60.0))
    xyxy = project_vertices_bbox_xyxy(np.asarray(box.vertices), R, t, K, w, h)
    assert xyxy is not None
    assert 0.0 <= xyxy[0] < xyxy[2] <= w
    assert 0.0 <= xyxy[1] < xyxy[3] <= h


def test_websocket_protocol_and_idle_frame_flow(tmp_path: Path) -> None:
    # Build minimal synthetic library + engine (CPU, no heavy checkpoint needed for IDLE & config tests)
    lib = AssetLibrary(
        assets_dir=tmp_path / "assets",
        robodojo_dir=tmp_path / "empty_rd",
        robotwin_dir=tmp_path / "empty_rt",
        curated_dir=tmp_path / "empty_cur",
        auto_load=True,
    )
    engine = LiveTrackingEngine(lib, device="cpu", vram_profile="ultra_low")
    app = create_app(lib, live_engine=engine)
    client = TestClient(app)

    # Static JS & live status routes
    assert client.get("/static/live.js").status_code == 200
    r_st = client.get("/api/live/status")
    assert r_st.status_code == 200
    assert r_st.json()["state"] == "IDLE"
    assert r_st.json()["vram_profile"] == "ultra_low"
    assert client.get("/api/demo-videos").status_code == 200

    # WebSocket connection, config update, and binary JPEG frame echo
    img = np.full((120, 160, 3), 42, dtype=np.uint8)
    ok, buf = cv2.imencode(".jpg", img)
    assert ok
    pkt = struct.pack(">I", 7) + buf.tobytes()

    with client.websocket_connect("/ws/track") as ws:
        init_msg = ws.receive_json()
        assert init_msg["type"] == "status"
        assert init_msg["state"] == "IDLE"

        ws.send_text(json.dumps({"cmd": "set_config", "fov_deg": 58, "fast_motion": False}))
        cfg_msg = ws.receive_json()
        assert cfg_msg["type"] == "status"
        assert cfg_msg["config"]["fov_deg"] == pytest.approx(58.0)
        assert cfg_msg["config"]["fast_motion"] is False

        ws.send_bytes(pkt)
        pose_msg = ws.receive_json()
        assert pose_msg["type"] == "pose"
        assert pose_msg["seq"] == 7
        assert pose_msg["state"] == "IDLE"
        assert pose_msg["frame_w"] == 160
        assert pose_msg["frame_h"] == 120

        ws.send_text(json.dumps({"cmd": "reset"}))
        rst_msg = ws.receive_json()
        assert rst_msg["type"] == "status"
