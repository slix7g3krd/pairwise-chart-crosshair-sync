# pairwise-chart-crosshair-sync

## 领域

应用开发

## 主题

多图十字线联动与共享视口

## 说明

索引按时间值对齐、吸附按滞回阈值、缩放按共享视口。

## 目录

- `web/__init__.py`
- `web/crosshair.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_crosshair.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
