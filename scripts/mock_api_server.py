from __future__ import annotations

from core.mock_api import _parse_args, run_demo_server


if __name__ == "__main__":
    args = _parse_args()
    run_demo_server(host=args.host, port=args.port)

