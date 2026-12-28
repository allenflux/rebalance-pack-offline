"""Rebalance offline changes. Bound node file access to deployment roots."""
import os
from pathlib import Path
import folder_paths

def within(root, candidate):
    root=Path(root).resolve()
    path=(root/candidate).resolve()
    if not path.is_relative_to(root):
        raise ValueError("路径必须在已配置的 ComfyUI 目录内，例 input/images。")
    return str(path)

def media_path(value):
    if not value:
        return value
    roots=[Path(folder_paths.get_input_directory()).resolve(), Path(folder_paths.get_output_directory()).resolve()]
    roots += [Path(x).resolve() for x in os.environ.get("COMFYUI_REBALANCE_MEDIA_ROOTS","").split(os.pathsep) if x and Path(x).is_absolute()]
    path=Path(str(value).strip().replace(chr(92),"/"))
    if not path.is_absolute():
        if path.parts and path.parts[0] in ("input","output"):
            path=roots[int(path.parts[0]=="output")].joinpath(*path.parts[1:])
        else:
            path=roots[0]/path
    path=path.resolve()
    if not any(path.is_relative_to(root) for root in roots):
        raise ValueError("directory_path 需位于 ComfyUI input、output 或管理员设置的 COMFYUI_REBALANCE_MEDIA_ROOTS 内，例 /srv/images。")
    return str(path)

def cache_file(name):
    name=str(name).strip() or "conditioning.pt"
    if not name.endswith(".pt"):
        name += ".pt"
    if "/" in name or chr(92) in name or ":" in name or name==".pt":
        raise ValueError("filename 请填单个文件名，例如 conditioning.pt。")
    folder=Path(within(folder_paths.get_input_directory(),"conditioning"))
    if folder != Path(folder_paths.get_input_directory()).resolve()/"conditioning":
        raise ValueError("conditioning 目录不允许重定向。")
    path=folder/name
    if path.is_symlink():
        raise ValueError("filename 不允许符号链接。")
    return str(path)
