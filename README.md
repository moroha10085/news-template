# news-template

技術トピック記事（1ページに数本）をHTMLに組み立てるためのテンプレートです。

- `template.html`: ページの雛形。`{{TITLE}}` `{{HEADING}}` `{{TOC}}` `{{ARTICLES}}` を置き換えます。
- `style.css`: 雛形と同じスタイルを外部ファイルにしたもの。
- `build.py`: JSONから記事ページを書き出すスクリプト。標準ライブラリだけで動きます。

## 使い方

```
python3 -I build.py input.json out.html
```

`template.html` は `build.py` と同じディレクトリから読み込まれるので、どこから実行しても構いません。

## input.json の形式

```json
{
  "title": "ページの<title>",
  "heading": "見出し（例: 2026年12月3日）",
  "articles": [
    {
      "id": "anchor-id",
      "category": "カテゴリ",
      "title": "記事タイトル",
      "toc_title": "目次に出すタイトル",
      "toc_sub": "目次に出す補足",
      "body_html": "<p class=\"lead\">…</p><h3>…</h3><p>…</p>",
      "sources": [{ "name": "出典名", "url": "https://example.com/page" }]
    }
  ]
}
```

- `body_html` は h2 の後に入る本文のHTMLで、エスケープされません。`<p class="lead">`、`<h3>`、`<p>`、任意で `<div class="fig">`、`<p class="note">` を使います。
- `id` は英小文字・数字・ハイフン以外が取り除かれます。空になった場合は `a1` のような連番になります。
- `sources` の `url` は `https://` で始まり、クエリやフラグメントを含まないものだけが出力されます。
- それ以外の文字列フィールドはHTMLエスケープされます。
