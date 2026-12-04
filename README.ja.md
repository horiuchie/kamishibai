# kamishibai

[English](README.md) · **日本語**

紙芝居は、絵を一枚ずつ見せながら物語を伝える日本の文化だ。`kamishibai` は、仕様や議論の内容、技術や法律のような難しい話をストーリー仕立ての紙芝居にするスキルだ。

なじみのない考え方を身近な例え話に置き換え、登場人物の短い会話と Mermaid の図で一つの問いに答える。AIの説明が専門用語ばかりで読みづらいときも、物語を一場面ずつ追うと、要点がすっと頭に入る。

形式を指定しなくても、チャットの返信で紙芝居を最後まで読める。同じ内容のHTMLファイルも開ける。

## Codexにインストールする

Codexのチャットに次のメッセージを貼り付ける。

```text
$skill-installer https://github.com/horiuchie/kamishibai/tree/main/kamishibai にあるスキルをインストールして。
```

インストールが終わったら、Codexの次のメッセージで `$kamishibai` を試せる。

```text
$kamishibai 月の途中でプランを変えたら、旧プランと新プランにそれぞれいくら払うの？ 2枚の紙芝居で説明して。
```

## Claude Codeにインストールする

Node.js 22.20以上を用意し、スキルを使いたいプロジェクトのフォルダで次のコマンドを実行する。この端末のすべてのプロジェクトで使うには、末尾に `--global` を付ける。[Skills CLIのガイド](https://github.com/vercel-labs/skills#install-a-skill)

```sh
npx skills add horiuchie/kamishibai --skill kamishibai --agent claude-code
```

そのプロジェクトでClaude Codeを開き、`/kamishibai` に続けて質問を入力する。

```text
/kamishibai 月の途中でプランを変えたら、旧プランと新プランにそれぞれいくら払うの？ 2枚の紙芝居で説明して。
```

## 専門用語をストーリー仕立てにすると

たとえば、OAuth 2.0 と OpenID Connect の仕様を紙芝居にしてみよう。

- **PKCE（OAuth 2.0）は「引換券を守る合言葉」。** アプリは今回だけの秘密の合言葉（`code_verifier`）を作る。先に受付に預けるのは、合言葉から計算した照合用の値（`code_challenge`）だ。引換券（認可コード）を使うときに、アプリは受付に合言葉を伝える。受付は同じ計算をして、預かった値と一致したら許可証を渡す。引換券を拾った人は合言葉を知らないので、許可証を受け取れない。[PKCEの仕様（S256方式）](https://www.rfc-editor.org/rfc/rfc7636.html#section-4.6)
- **nonce（OpenID Connect）は「今回の注文番号」。** アプリはログインを頼むたびに、新しい注文番号を付けて手元に控える。ログイン先から本人証明書（IDトークン）が届いたら、そこに書かれた番号を控えと照合する。前回の証明書が届いても、番号が違うので取り違えずに済む。[OpenID Connectの仕様](https://openid.net/specs/openid-connect-core-1_0.html#IDTokenValidation)

## Codexとの会話例

自社ECと外部モールで倉庫在庫を共有し、モールへの在庫反映には数分かかる。両方から最後の1点に注文が来たら、どこで引当を確定するのか。下の画像では、Codexの実際の返答に含まれる Mermaid を図として表示している。

ミナは自社ECから、ソウはモールから、同じ赤いマグを注文する。倉庫係が最後のマグを片方の注文に取り置く場面が、共有在庫の確認と引当の記録を一度に確定する処理に当たる。

![自社ECとモールの二重引当をどう防ぐかという問いに、Codexが紙芝居で答える。1枚目では、ミナとソウが別々の売り場から同じ倉庫係に最後の赤いマグを注文する。](docs/images/codex-inventory-ja-chat.png)

## 2ページで読めるサンプル

| 題材 | 紙芝居で答える問い |
| --- | --- |
| OAuth 2.0 | 写真サービスのパスワードを渡さずに、別のアプリに写真を読む権限を与えるには？ [紙芝居を読む](https://horiuchie.github.io/kamishibai/examples/oauth2/oauth2-manga-offline.html) · [Read in English](examples/oauth2/en/oauth2-manga-offline.html) |
| 請求処理 | 月の途中でプランを変えたら、請求書のどの期間に、どの料金が載る？ [紙芝居を読む](https://horiuchie.github.io/kamishibai/examples/billing/billing-manga-offline.html) · [Read in English](examples/billing/en/billing-manga-offline.html) |
| 在庫引当 | モールへの在庫反映が遅れるなか、自社ECとモールから同時に注文が来たら、どこで引当を確定すれば二重販売を防げる？ [紙芝居を読む](https://horiuchie.github.io/kamishibai/examples/inventory-reservation/inventory-reservation-manga-offline.html) · [Read in English](examples/inventory-reservation/en/inventory-reservation-manga-offline.html) |

オフラインで読むときは、GitHubで `*-manga-offline.html` を開き、**Download raw file** を選んで保存する。日本語版は各作品のフォルダ、英語版はその中の `en/` にある。[HTMLファイル一覧](examples/)
