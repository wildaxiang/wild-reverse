# 网页维护

七篇文章只改仓库根目录的 Markdown。首页目录的问题取自根目录 README，图解页从章节里的图片链接生成。保持 `编号-标题.md` 和 `[![图片说明](assets/文件名.png)](assets/文件名.png)` 格式；章节图标放在 `site/art/编号.webp`。术语释义在 `site/reader.js`。

## 本地查看

使用 Python 3.10 或更高版本，不需要 Pandoc。在仓库根目录首次准备环境：

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r site/requirements.txt
```

以后修改文章或配图，只需重新构建：

```sh
.venv/bin/python -I site/build.py
```

双击 `dist/index.html` 即可离线阅读。也可用 `python3 -m http.server 8000 --directory dist --bind 127.0.0.1` 在本地预览。`dist/` 是生成物，不要手改或提交。需要干净的交付副本时，给脚本传入新的空输出目录。

## GitHub Pages

在仓库 Settings → Pages → Build and deployment → Source 选择 GitHub Actions。将正文、配图、`site/` 和 `.github/workflows/pages.yml` 一起推到 `main` 后，工作流会重新构建并只发布 `dist/`。已经推送时也可到 Actions → 发布野生逆向 → Run workflow，选择 `main`。以部署任务返回的地址为准。

自动发布只监听根目录 README、编号章节、`assets/` 下的 PNG、站点代码与素材、依赖清单和工作流。只改提示词或 `site/README.md` 不触发部署。每次构建仍会安装依赖，但会按 `site/requirements.txt` 缓存 pip 下载的文件。

发布前检查首页、章节内跳转和图解放大。网页使用相对路径，既能放在域名根目录，也能放在 `/wild-reverse/` 子目录。站点不需要后端、在线字体或第三方脚本。
