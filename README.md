# ImageTools

ゲーム素材づくりなどで使う、画像処理系の小さなツール集です。
使うだけならインストールは要りません。公開ページから開いてください。
公開ページは Vite でビルドした結果を GitHub Actions から配信しています。ツールは TypeScript で書いています(単体 HTML からの移行の経緯は #37)。
画像の読み込みから書き出しまで、処理はすべてブラウザの中で行われます。フォントなどの読み込みで外部へアクセスすることはありますが、画像ファイルを送信することはありません。

- 公開ページ: https://ogsoonyn.github.io/ImageTools/ (GitHub Pages)

## ツール一覧

| ツール | 用途 | 入力 | 出力 | ファイル |
| --- | --- | --- | --- | --- |
| Aseprite シート変換 | Aseprite のファイルをスプライトシートに書き出す。レイヤーの表示切替、キャンバスのセル分割、余白の切り詰め、並べ方(横一列・縦一列・グリッド・セルごとに行)を指定できる | `.ase` / `.aseprite` | スプライトシート PNG + Aseprite 互換 JSON | [`tools/aseprite-sheet-converter.html`](tools/aseprite-sheet-converter.html) |
| スプライトシート作成 | 連番画像やスクリーンショット(Ctrl+V で1枚ずつ貼り付け。ドロップ・ファイル選択も可。まとめて入れた連番はファイル名の自然順)を並べ替え・削除し、1枚のスプライトシートにまとめる。背景の透過は、外側からつながった背景だけ / 指定色すべて(キーカラー。マゼンタなど)から選べ、境界のぼかしと背景色の混ざりの除去もできる。煙や光などの加算合成素材向けに、暗い部分ほど透明にする「輝度をアルファに」(黒点・白点・色の扱い)も使える。全コマ共通のトリミング範囲(コマ間で絵が変化している範囲の自動検出つき)、透過後の絵の範囲での位置揃え(下端・上端・左端・右端・中央。コマ整列ツールと同じく、端で揃えたまとまりをセル中央に置く。セルを絵に合わせて詰めて余白を付けることも可)、コマごとの位置の微調整(前のコマを重ねて表示)、セルの4の倍数への切り上げ・シート全体の2の累乗化ができる。名前に `列x行` が入った画像1枚は、できあがったシートとして並べ替えずに透過だけ行う(旧 Keyout Sprite Packer の URL から開いたときは、1枚ならいつもシートとして扱う)。プレビューは背景色の切り替えと加算合成での確認に対応 | 連番 PNG / BMP / JPG など(複数)、クリップボードの画像、または既存のシート画像 1 枚 | スプライトシート PNG(末尾 `_列x行`)+ Aseprite 互換 JSON(Hash / Array) | [`tools/sprite-sheet-maker.html`](tools/sprite-sheet-maker.html) |
| アイコン一括生成 | 1枚の元画像から favicon 一式(favicon.ico・apple-touch-icon・Android Chrome 用・maskable)、iOS(AppIcon 1024px)、Android(mipmap 各密度・Play ストア用)、Windows(.ico)、任意サイズのアイコンをまとめて作る。余白・角丸・背景色・縮小方式(なめらか / ドット絵向けニアレスト)を指定できる | PNG / JPG / WebP / SVG | ZIP(PNG・ICO・site.webmanifest・HTML スニペット・Contents.json)、または 1 枚ずつ PNG | [`tools/icon-generator.html`](tools/icon-generator.html) |
| 揺れものアニメーター | 1枚絵に楕円の揺れ領域を置き、体の動き(弾む・上下・左右・着地)に遅れて揺れるバネの動きと、膨張・縮小・膨張縮小の変形を付けたループアニメーションを作る。ドット絵モードでは揺れ幅を整数ピクセルに丸めて最近傍で取るので新しい色が増えない。再生速度や枚数を変えても動きの中身は変わらない | PNG / JPG / WebP など(1枚) | スプライトシート PNG + Aseprite 互換 JSON(Array) | [`tools/jiggle-animator.html`](tools/jiggle-animator.html) |
| コマ整列ツール | 1枚の画像にバラバラに置かれたアニメのコマを、背景色(または透明部分)との差と連結領域から自動で見つけて切り出し、アニメごとに格子状のスプライトシートへ並べ直す。結合距離で途切れた煙なども1コマにまとめられ、結合・削除・枠の追加や範囲調整・並べ替え・新しいアニメへの切り出しを手で直せる。コマはアニメ内で上下左右いずれかの端(または中央)に揃え、まとまり全体をセル中央に置く。背景は透過(境界のぼかし・色の混ざり除去つき)か背景色のまま | PNG / BMP / JPG / WebP(1枚)。Aseprite 互換 JSON を一緒に入れると、そのコマ区切りとタグで読む | スプライトシート PNG + Aseprite 互換 JSON(Hash / Array、アニメごとに frameTags) | [`tools/frame-sorter.html`](tools/frame-sorter.html) |
| ドット絵拡大ツール | ドット絵を整数倍(2・3・4・6・8倍)に拡大する。拡大のしかた(最近傍 / Scale2x・3x / xBR くっきり / xBR なめらか)を2つ選んで左右に並べ、表示位置を連動させて見比べられる。「輪郭を細く」を使うと、拡大で太くなる1ドットの輪郭を指定の太さ(初期値1ドット)に戻す。外側の輪郭は透明に接する側を残し、内側の線は中心線から太さを戻し、目のような小さな点は元の形のまま拡大する。輪郭の色は自動で選ばれ、パレットから選び直せる。スプライトシートはコマごとに別々に拡大して、隣のコマの色が境目ににじまないようにできる。縁に半透明のにじみは出さない | PNG / GIF / WebP など(1枚) | PNG | [`tools/pixel-upscaler.html`](tools/pixel-upscaler.html) |
| ドット絵 中割りツール | 2枚以上のキー絵から中割りを自動で作る。同じ色の画素どうしを、全体のずれ(重心・外接矩形)を差し引いた移動距離が小さくなるように結び、途中の位置を整数に丸めて置くので、キー絵にない色は出ない。つながった絵のかたまりごとの対応づけ、色が足りないときの近い色どうしの対応、数が合わない画素の扱い(近くへ寄せる / 途中で現れる・消える)、重なったときの優先、1ドットの穴埋めを選べる。区間ごとに枚数(1〜7)とつなぎ方(一定・ゆっくり始める・止まる・両方)を指定でき、最後のキーから最初へもつなげる。できたコマはペン・消しゴム・スポイト・塗りつぶし・選択移動で手直しでき(前後のコマを重ねて表示)、作り直すときは手直しを残すか選べる | PNG など(複数)、またはスプライトシート 1 枚を列数・行数で分割 | スプライトシート PNG、GIF、APNG(整数倍に拡大可) | [`tools/pixel-inbetween.html`](tools/pixel-inbetween.html) |
| シート仕上げ | できあがったスプライトシートを読み込み、コマ単位で直して同じ形式で書き出す。シートの1行を1つのアクションとして扱い、ドラッグでの並べ替え(別の行へ移す)・複製・反転コマの追加・コマごとの位置ずらし・下端/中央での一括の揃えができる。編集しながら再生するアニメ確認(FPS / コマごとの時間、往復、アクション別)、アクション内でループするオニオンスキンと前コマとの差分表示、横線・縦線の基準ライン、ペン・消しゴム・スポイト・塗りつぶし・範囲選択の移動とコピー・左右対称ペンでのドット修正を備える。表情などの差分は差分パーツとして別に持ち、コマごとの位置で重ねる(元の絵を直すと全差分に反映)。フィルタ(ぼかし・シャープ・アウトライン・明るさ/コントラスト・色相/彩度/明度・減色・色置換)は「色を増やさない」でシートにある色に寄せられる。セルの大きさ変更、背景透過、作業の保存と自動保存もできる | スプライトシート PNG など(ファイル名末尾の `_列x行` で分割、または手入力)。Aseprite 互換 JSON があればコマ位置・表示時間・タグも読む | スプライトシート PNG(末尾 `_列x行`)+ Aseprite 互換 JSON(アクションごとに frameTags)。差分は行を足すか別ファイル | [`tools/sprite-polish.html`](tools/sprite-polish.html) |

### Aseprite シート変換

![Aseprite シート変換の画面](docs/images/aseprite-sheet-converter.png)

### スプライトシート作成

![スプライトシート作成の画面](docs/images/sprite-sheet-maker.png)

「Keyout Sprite Packer」と「スクショ スプライトシート」はこのツールにまとめました。古い URL(`tools/keyout-sprite-packer.html`・`tools/screenshot-sprite-sheet.html`)を開くと、このツールへ自動で移ります。スクショ スプライトシートで保存していた設定は引き継ぎます。

### アイコン一括生成

![アイコン一括生成の画面](docs/images/icon-generator.png)

### 揺れものアニメーター

![揺れものアニメーターの画面](docs/images/jiggle-animator.png)

### コマ整列ツール

![コマ整列ツールの画面](docs/images/frame-sorter.png)

### ドット絵拡大ツール

![ドット絵拡大ツールの画面](docs/images/pixel-upscaler.png)

### ドット絵 中割りツール

![ドット絵 中割りツールの画面](docs/images/pixel-inbetween.png)

### シート仕上げ

![シート仕上げの画面](docs/images/sprite-polish.png)

## 使い方

次のどちらかで開きます。

1. **公開ページから開く**: https://ogsoonyn.github.io/ImageTools/ の一覧から使いたいツールを選びます。
2. **ローカルで開く**: リポジトリを clone し、`npm ci` のあと `npm run dev` を実行して、表示された URL(http://localhost:5173/)を開きます。

開いたら、画像ファイルを画面にドラッグ&ドロップするか、ファイル選択ボタンから読み込みます。
設定を調整してプレビューを確認し、「PNGを保存」「JSONを保存」(アイコン一括生成は「ZIPで一括保存」)で書き出します。

### 保存先

Chrome・Edge では、保存のたびに保存ダイアログが開き、最初は最後にファイルを読み込んだフォルダを表示します(読み込み元のフォルダが分からないときは、前回保存したフォルダ)。
ヘッダーの「保存先」でフォルダを設定すると、ダイアログを出さずにそのフォルダへ直接保存します。同じ名前のファイルがあれば上書きしてよいか確認します。複数のファイルをまとめて書き出すとき(シート仕上げの差分ごとのシートなど)は、保存先フォルダが未設定なら保存するフォルダを1回だけ選びます。ダウンロードやデスクトップなどのフォルダそのものはブラウザの制限で選べないことがあります(その中に作ったフォルダは選べます)。設定は全ツール共通で、ブラウザに記憶します(次に開いたとき、ブラウザが書き込みの許可をもう一度求めることがあります)。
Firefox・Safari ではこれらの機能が無いため、ブラウザのダウンロードフォルダに保存します。

### ツールをつないで使う

シートを作るツール(Aseprite シート変換・スプライトシート作成・コマ整列ツール)には「仕上げツールで開く」ボタンがあります。
押すと、いま作っているシート(PNG と Aseprite 互換 JSON)を保存せずに、シート仕上げツールの新しいタブへそのまま渡します。アクション名(frameTags)や表示時間も引き継ぎます。

| どこから | ボタン | 渡すもの |
| --- | --- | --- |
| シートを作る3つのツール | 仕上げツールで開く | シート PNG + JSON |
| Aseprite シート変換 | コマ整列ツールで開く | シート PNG + JSON。コマ整列ツールは JSON のコマ区切りとタグ(入れ子のときは一番狭いタグ)のとおりにコマとアニメを作る |
| シート仕上げ | 拡大ツールで開く | 書き出すシート(1枚目)。拡大ツールはファイル名の `_列x行` でコマごとの拡大にする |
| シート仕上げ | 中割りツールで開く | 選んだコマのアクションの各コマ(キー絵として順に並ぶ) |
| ドット絵 中割り | 仕上げツールで開く | 中割りしたシート(等倍)+ 表示時間入りの JSON |

ドット絵拡大ツールは、コマごとに拡大したときの保存名の末尾にも `_列x行` を残します。ドット絵 中割りツールは、1枚だけ読んだ画像の名前の最後に `列x行` があり、その数で割り切れるときは、シートとして分割します(拡大ツールも同じ条件でコマごとの拡大にします)。
ポップアップがブロックされたときは、ブラウザの許可を確認してください。

> [!NOTE]
> ツールの HTML を `file://` で直接開いても動きません。公開ページか `npm run dev` で開いてください。

## 開発

ビルドには Node.js 22 以降と npm を使います。テストは Python(uv)です。

```bash
npm ci              # 初回のみ
npm run dev         # 開発サーバー(http://localhost:5173/)
npm run build       # 型チェックのあと dist/ に出力
npm run preview     # dist/ を配信して確認
```

`index.html` と `tools/*.html` はすべてビルドの入口になり、同じパスで `dist/` に出力されます。`samples/` と `icons/` もそのまま `dist/` にコピーされます(アイコンは外から `icons/apple-touch-icon.png` などの決まった URL で取れるようにするため)。
`main` に push すると [`deploy.yml`](.github/workflows/deploy.yml) がビルドして GitHub Pages に公開します。

## ディレクトリ構成

```
ImageTools/
├── index.html   ツール一覧ページ(GitHub Pages のトップ)
├── tools/       各ツールの HTML(マークアップだけ)
├── src/
│   ├── common/  全ツール共通のスタイル(style.css)と JS(it.ts)
│   └── tools/   ツールごとの TypeScript とスタイル(src/tools/<ツール名>/)
├── templates/   新規ツール用のテンプレートと共通UIの仕様
├── samples/     ツールで試せるサンプル素材
├── icons/       アプリのアイコン(元絵 app-icon.svg と、そこから書き出した favicon.ico・apple-touch-icon.png)
├── scripts/     アイコンの書き出しスクリプト(gen_icons.py)
├── tests/       Playwright のスモークテスト(PR ごとに GitHub Actions で実行)
├── .github/workflows/
│   ├── smoke.yml   ビルドしてスモークテストを実行
│   └── deploy.yml  ビルドして GitHub Pages に公開
├── package.json     ビルド用の npm 設定(Vite / TypeScript)
├── vite.config.ts   Vite の設定(入口の列挙、samples/・icons/ のコピー)
├── tsconfig.json
├── docs/
│   └── images/  README 用のスクリーンショット
├── .nojekyll    GitHub Pages で Jekyll 処理を無効にする
├── LICENSE
└── README.md
```

## アプリのアイコン

トップと各ツールのページは `icons/` の favicon.ico(16・32・48px)と apple-touch-icon.png(180px、白地)を読み込みます。元絵は `icons/app-icon.svg` です。
元絵を直したら、`uv run python scripts/gen_icons.py` で書き出し直します(Chromium で描くので、Chromium の指定はスモークテストと同じく `tests/README.md` を参照)。

## 新しいツールを追加するには

1. [`templates/`](templates/) のテンプレートを `tools/` にコピーし、ファイル名を内容が分かる英小文字のケバブケースにします(例: `tools/palette-swapper.html`)。
2. テンプレートの共通ブロック(テーマ、ヘッダー、保存、ドラッグ&ドロップなど)はそのまま残し、ツール固有の処理を書き足します。共通ブロックの扱いは [`templates/README.md`](templates/README.md) を参照してください。
3. 外部の JS/CSS(Tailwind CDN を含む)は読み込みません。ライブラリが要るときは npm で入れて import します。既存ツールと同様、フォントは Google Fonts から読み込んで構いません。
4. この README の「ツール一覧」と、トップの一覧ページ(`index.html`)にツールを追加します。
5. スクリーンショットを `docs/images/<ツールのファイル名>.png` に置き、README に貼ります。
6. `npm run build` のあと `uv run pytest` でスモークテストを実行し、コンソールのエラー/警告が出ないことを確認します。手順は [`tests/README.md`](tests/README.md) を参照してください(`tools/*.html` は自動でテスト対象になります。「PNGを保存」「JSONを保存」ボタンがあるツールには「サンプルを読み込む」ボタンも必要です)。

## ライセンスと素材の出所

- コード: [MIT License](LICENSE)
- フォント: [Google Fonts](https://fonts.google.com/) から読み込んでいます(いずれも [SIL Open Font License 1.1](https://openfontlicense.org/))。
  - Aseprite シート変換: DotGothic16 / IBM Plex Sans JP / JetBrains Mono
- サンプル素材: 出所とライセンスは [`samples/README.md`](samples/README.md) に記載します。
- Aseprite は [Igara Studio](https://www.aseprite.org/) の製品です。このリポジトリは Aseprite の公式ツールではありません。
