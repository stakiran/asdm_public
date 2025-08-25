# ARD(Architecture Decision Records)
- Status は😪（まだ採用してない）、🏃（採用した）

## number
- (Title): 
- (Context)
    - .
    - .
    - . 
- (Decision): ●●にします
- (Status): 😪、🏃
- (Consequences):
    - (日付) (感想)

## 9
- (Title): GitHub Pages のテーマはどうする？
- (Context)
    - 公式から一覧で見れないので整理した → [GitHub Pagesのテーマ一覧にアクセスできないのでつくります - 3stao](https://scrapbox.io/stao/GitHub_Pages%E3%81%AE%E3%83%86%E3%83%BC%E3%83%9E%E4%B8%80%E8%A6%A7%E3%81%AB%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9%E3%81%A7%E3%81%8D%E3%81%AA%E3%81%84%E3%81%AE%E3%81%A7%E3%81%A4%E3%81%8F%E3%82%8A%E3%81%BE%E3%81%99)
    - 公式テーマは「Zipで入手」的なボタンがデフォルトであり、このドキュメントには合わない
    - 2025/08/25 久々に使うが、
        - `_config.yaml` がデフォルトでつくられず、やりづらい
        - 何もない場合はプレーンなテーマが使われるようだ
    - テーマの HTML をいじれば、細かい挙動はカスタマイズ可能
    - デメリットとして Jekyll 問題に遭遇する。以下例
        - リンク中の ` | ` がテーブルとして解釈されて崩れる
        - URL を書いただけでリンクがつかず、`<>` で囲まねばならない
- (Decision): テーマなしでいきます
- (Status): 🏃
- (Consequences):
    - 2025/08/25 テーマなしでも見やすいのでこれでいい。Jekyll 問題は手で直した

## 8
- (Title): 提供方法は GitHub で読むだけ？ウェブサイト、PDF、ePub などはどうする？
- (Context)
    - ウェブサイト: GitHub Pages が最もかんたんだが、右記デメリット → ビルド少し遅い、Jekyll の癖が強い、使えるテーマが限定的だし差別化もできない
    - ウェブサイトの別案として Vercel は実績があるし、設定のテンプレもあるけど、ちょっと面倒で、やるなら理由がほしいくらい
    - 今回はオープンソース的に軽量に提供したいし、生成 AI 利活用もしやすくしたいので、PDF や ePub で出すつもりはない
- (Decision): GitHub リポジトリ上 + GitHub Pages にします
- (Status): 🏃
- (Consequences):
    - ...

## 7
- (Title): 貢献ガイドの方針
- (Context)
    - Issues や discussions の可否
    - Pull Requests の可否
    - このドキュメントは筆者の作品であり、協業は前提としていない
    - ググって良さそうなサンプルを一つ: https://github.com/asciidwango/js-primer/blob/master/CONTRIBUTING.md
- (Decision): 協業は前提とせず、作品としてもいったん完結しているが、訂正修正くらいはやるかもくらいにする
- (Status): 🏃
- (Consequences):
    - 2025/08/25 [CONTRIBUTING.md](CONTRIBUTING.md)を作成

## 6
- (Title): ライセンスは MIT にする
- (Context)
    - from #4
    - MIT はオープンソースライセンスの中でも最もゆるい部類
    - 筆者は普段 MIT ライセンスを愛用している
- (Decision): MIT にします
- (Status): 🏃
- (Consequences):
    - 2025/08/25 MIT 採用開始、これでリリースする

## 5
- (Title): 011.md にて他の発達障害、特に ADHD や LD も挙げるどうか
- (Context)
    - 元々は挙げていなかった
    - 話題で言えば「ASDとは別のハンデ」を論ずるものであり、挙げても問題はない
    - ADHD や LD の併発は珍しくなく、需要はある
    - 筆者はどちらも当事者ではなく、大したことが書けない
    - 本書は筆者という「ひとりの濃い例」にフォーカスしており、単に一般論や抽象論をまとめる意義は薄い
- (Decision): 扱いません
- (Status): 🏃
- (Consequences):
    -  2025/08/11 書こうとしたが、大したことが書けなかったので中止

## 4
- (Title): ライセンスは「無い」で良いのか、オープンソースじゃダメなのか
- (Context)
    - コードではなくドキュメントを扱っており、筆者の成果物として完結させたいため、現在は「ありません」にしている
    - 反響や反応次第では、オープンソースに倒しても良いと考えている
- (Decision): 様子見して「ありません」を維持します
- (Status): 😪
- (Consequences):
    - 2025/08/07 「ありません」で様子見中
    - 2025/08/25 と思ったが、オープンに活用できた方が便利なので MIT にしたい
    - to #6

## 3
- (Title): ファイル名を連番にする
- (Context)
    - 従来のファイル名の例: `ASDと合理的配慮.md`
    - 従来のファイル名のメリットは、GitHub や VSCode のファイル一覧から見やすいこと
    - 従来のファイル名のデメリットは、リンクを張りづらいこと。また名前を修正したときの追従も大変であること
    - Cosense のようなネットワーク型ツールに慣れていると、リンクは頻繁に張るため、リンクの張りやすさは死活問題
    - リンクを貼りやすくするためにファイル名は連番にして、index などで対応をつくるのはどうか
- (Decision): 連番にします
- (Status): 🏃
- (Consequences):
    - 2025/08/07 現在7ファイルあるが、連番方式に変更して様子見する
    - 2025/08/21 50ファイル超えたが運用に問題なし

## 2
- (Title): 脚注の書き方
- (Context)
    - Markdown 記法としてサポートされている
    - 環境によって動作したりしなかったりする。たとえば `- [^1]: https://...` のようにリスト表記の中に入れるとどうなるか、サブリストの場合はどうなるかなど
    - [GitHubのリファレンス](https://docs.github.com/ja/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#footnotes)
    - 環境に左右されたくない場合、リンクは諦めて番号の対応だけ書く手法もある（番号つきリストにも同じことが言える）
- (Decision): Markdownの脚注記法は採用せず、番号を対応付ける程度に留める
- (Status): 🏃
- (Consequences):
    - 2025/08/21 視覚的に見づらく、ジャンプも面倒でだるいかも。書くときは楽だが、読むときが易しくない
    - 2025/08/22 一つ試してみたが、脚注記法素直に使った方が良さそう
    - 2025/08/22 書き方に融通が利かないので、脚注記法は微妙だと思った
        - ![](images/250822_052555.png)
        - ![](images/250822_052643.png)

## 1
- (Title): クリップボードからの画像貼り付け方法
- (Context)
    - Paste Image 拡張機能が一般的だが、拡張機能インストールが必要
    - v1.79 からは標準機能でサポートされたが、設定に融通が利かない（日付名不可能）
- (Decision): Paste Image にします
- (Status): 🏃
- (Consequences):
    - 2025/08/05 ctrl + alt + v と alt が必要なのは慣れないが、それ以外はイメージ通り動作してくれてそう
