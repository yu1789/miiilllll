# エアライン経営（Airline Manager）案内サイト

GitHub Pages で公開する、アプリの紹介・サポート・プライバシーポリシーのサイトです（日本語・英語・中国語）。

| ページ | 日本語 | English | 中文 |
|---|---|---|---|
| トップ | `/` | `/en/` | `/zh/` |
| プライバシーポリシー | `/privacy/` | `/en/privacy/` | `/zh/privacy/` |
| サポート | `/support/` | `/en/support/` | `/zh/support/` |

## 更新方法

HTML は `tools/build.py` から生成しています。文章や連絡先を変えるときは `tools/build.py`（先頭の `CONFIG`）を編集して、

```
python tools/build.py
```

を実行し、生成された HTML をコミットしてください。
