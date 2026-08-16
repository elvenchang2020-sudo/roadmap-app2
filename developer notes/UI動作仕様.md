## Login画面
| 要素 | 動作 |
|---|---|
| Account ID | 必須入力 |
| Password | 必須入力。入力文字は伏せて表示 |
| Log in | 認証成功時はHomeへ移動。失敗時はエラーを表示 |
| Sign up | Signup画面へ移動 |

## Signup画面
| 要素 | 動作 |
|---|---|
| Account ID | 必須入力。登録済みIDは使用不可 |
| Password | 必須入力 |
| Confirm Password | Passwordと同じ値を入力 |
| Sign up | 入力に問題がなければユーザーを登録し、Loginへ移動 |
| Log in | Login画面へ移動 |

## Home画面
| 要素 | 動作 |
|---|---|
| Search | アニメタイトルで視聴履歴を検索 |
| Add viewing history | Add Viewing History画面へ移動 |
| Edit | 選択した視聴履歴を編集 |
| Delete | 確認後、選択した視聴履歴を削除 |
| Log out | ログアウトしてLogin画面へ移動 |
| This week | 今週の合計視聴時間を表示 |

## Add Viewing History画面
| 要素 | 動作 |
|---|---|
| Anime Title | 必須入力 |
| Episode | 必須入力。1以上の整数 |
| Watched Date | 必須入力。日付形式 |
| Duration | 必須入力。1以上の数値 |
| Note | 任意入力 |
| Clear | すべての入力欄を空にして同じ画面に留まる |
| Save | 履歴を保存し、入力欄を空にして同じ画面に留まる |
| Go back to Home | Home画面へ移動 |
| 成功メッセージ | 保存成功後にのみ表示 |
