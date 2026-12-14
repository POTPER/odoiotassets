# 配置与资源仓库

这是公开资源仓库的初始模板。`catalog.json` 的列表初始为空。

在仓库外放置完整的 publish 副本，用工具的 `generate.py` 将方案生成到本仓库目录：

```bash
python3 /path/to/publish-switcher/generate.py /path/to/complete/publish /path/to/this-repository --id competition --name 比赛版 --version 1.0.0
```

生成后上传输出目录。生成器默认复制 .py/.json/.ttf、常用图片（PNG、JPEG、WebP、BMP、GIF、ICO、SVG、TIFF、AVIF）和 Assets 目录内的所有普通文件。启动和一键更新会补齐图片并替换内容变化的同名图片，保留本地独有图片。“Assets 资源”页仍只补缺失文件。

Assets 大文件可以用 generate.py --external-map 映射到 Releases HTTPS 地址，映射格式为相对文件路径到下载地址的 JSON 对象；实际文件留在完整 publish 源副本中用于生成大小和 SHA-256，映射文件不会再复制进输出仓库。不要以 Git LFS 指针代替实际资源，工具会拒绝部署指针。

工具默认不勾选主程序、模型或驱动。使用 `--extensions` 时要列出完整格式列表。旧清单只记录图片元数据（`payload_available=false`）时，需用新版生成器重新发布并上传文件内容。不要把备份、工具设置或凭证放进公开仓库。
