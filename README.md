# Python API Test Skeleton

基于 `uv` 管理 Python 版本、虚拟环境、依赖同步、锁文件和命令执行的 API 测试项目骨架。

面向服务 API 的 Python 测试项目骨架，覆盖自动化测试、稳定性测试和压测入口。

默认 `pytest` 用例走内存 mock 适配器，不依赖外部服务，也不要求本地先起端口。

## 工具链约定

- Python 工具链统一使用 `uv`
- 虚拟环境统一由 `uv` 创建和管理
- 依赖统一通过 `uv sync` / `uv add` / `uv remove` / `uv lock` 维护
- 命令统一通过 `uv run` 执行
- 默认依赖组为 `dev`
- 可选测试能力通过 `dependency-groups` 管理
- 构建后端使用 `uv_build`

## 目录说明

- `src/oai_register_api_tests/`：项目主包，包含配置、请求客户端、日志、mock 服务和通用工具
- `tests/`：pytest 用例与测试数据
- `perf/`：Locust 压测入口
- `scripts/`：本地调试脚本
- `logs/`：运行日志输出目录
- `reports/`：测试报告输出目录
- `.github/workflows/ci.yml`：基于 `uv` 的 CI 流程

## 快速开始

```bash
uv sync
cp .env.example .env
uv run pytest
```

如果你需要压测、并行执行或报告能力，再同步对应依赖组：

```bash
uv sync --group perf
uv sync --group parallel
uv sync --group report
```

## 常用命令

运行全部自动化测试：

```bash
uv run pytest
```

只跑 smoke：

```bash
uv run pytest -m smoke
```

只跑稳定性测试：

```bash
uv run pytest -m stability
```

启动本地 mock API 服务：

```bash
uv run api-test-mock
```

兼容脚本入口：

```bash
uv run python scripts/mock_api_server.py
```

启动 Locust 压测：

```bash
uv run locust -f perf/locustfile.py --host http://127.0.0.1:18080
```

新增依赖示例：

```bash
uv add httpx
uv add --group parallel pytest-xdist
uv add --group report allure-pytest
```

更新锁定依赖：

```bash
uv lock
uv sync
```

## CI

仓库已提供 [`.github/workflows/ci.yml`](/root/Clouds/oai-register/.github/workflows/ci.yml#L1)，默认会执行：

- `uv lock --check`
- `uv sync --locked`
- `uv run pytest`
- `uv build`

## 落地建议

- 把 `src/oai_register_api_tests/mock_api.py` 里的示例接口替换成你的真实业务接口
- 把 `tests/data/` 下的示例数据扩展成真实测试集
- 把认证信息放到 `.env` 或 CI Secret，不要硬编码
- 使用 `uv add` 维护依赖，避免混用 `pip install`
- 需要报告时可以通过 `uv sync --group report` 补装 `allure-pytest`
- 默认开发解释器固定在项目的 `.python-version`，当前为 `3.14`，运行时兼容目标仍为 `Python 3.11+`
