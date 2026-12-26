# 成就存档

一个 JSON 文件，记着查到哪了、挖到什么、删掉什么。放在用户自己的文件夹里，**不要放进 skill 的文件夹**（更新 skill 会盖掉），不上传，不写进长期记忆。用户要删就删。

只记编号、时间和短标签。不抄邮件正文，不写邮箱地址、订单号、住址、别人的名字；邮箱用「工作」「个人」这样的代号。

```json
{
  "scope": { "mailboxes": ["个人", "工作"], "avoid": ["用户说不碰的话题"] },
  "searches": {
    "takeaway@个人": { "status": "done", "until": "2026-03-01", "rows": [["邮件编号", "2026-02-27T19:42:10+00:00", "平台甲；炸鸡店"]] },
    "price-alert@个人": { "status": "partial", "cursor": "下一页的标记，或最早查到的日期", "rows": [], "note": "被限流" }
  },
  "eggs": [
    {
      "name": "外卖连续剧", "code": "sqx1q…", "emoji": "📺", "art": "food-series",
      "rarity": "rare", "kind": "habit", "status": "keep",
      "fact": "连着 4 个周五，都是同一家炸鸡。", "punch": "每周五准时更新。",
      "count": 4, "at_least": false, "first": "2026-02-06",
      "evidence": [["个人", "邮件编号", "2026-02-06"]],
      "history": [["2026-03-01", "rare", 4]]
    }
  ]
}
```

- `searches` 的键是「[rules.json](rules.json) 里的搜索@邮箱代号」。`status`：`todo` 没查、`partial` 没查完、`done` 查完了。`until` 是查到哪天为止。
- `kind`：`coincidence` 巧合、`cross` 对起来、`habit` 固执、`gap` 空白、`count` 数量。
- `status`：`keep` 交出去；`unsure` 证据不足，写上 `why`，下次先补它；`cut` 用户删掉的，写上 `why`。`cut` 的留着别删，它就是黑名单。
- `code`：清单里的照抄；自己想的不写，脚本会发。
- `evidence`：每行是「邮箱代号、邮件编号、日期」。未读总数这类没有编号的，写成 `["个人", "未读总数", "2026-03-01"]`。
- `order`：用户亲自排过的才写，数字小的在前。

## 每一步怎么做

**开头**：有存档就先读。没有就新建，写好 `scope`，运行 `python3 scripts/archive.py plan 存档.json`，它会列出还要查什么。不能运行脚本，就自己照 rules.json 一类一类记。

**查的时候**：查完一类就存一次。被限流就记成 `partial` 和 `cursor`，先用手上的做，告诉用户还差什么，下次接着查。

**交出去**：`python3 scripts/archive.py text 存档.json 成就.txt --lang zh-Hans`，再交给 `make_cards.py`。它会按好笑程度排，挡掉没有证据的和用户删过的。只要前 20 条加 `--top 20`。

**改稿**：
- 删一条：改成 `cut`。
- 合并：留最好笑的那条，其余改成 `cut`，`why` 写「并进某某」。
- 补查：只查 `partial` 和 `unsure` 要的那几类。
- 改字：直接改 `name`、`fact`、`punch`，代码不动。

**只查新邮件**：
1. `plan` 会给出每类从哪天开始查，比上次往回多两天。按邮件编号去重，加进 `rows`，更新 `until`。
2. 用全部 `rows` 重新对一遍规则，跨着新旧两批的也能对上。只有数字用到新邮件时才动老成就。
3. 老成就：`code` 和 `first` 永远不改，更新 `count`、`fact`、`evidence`。次数到了门槛的 3 倍升一档品阶，10 倍升两档，只升不降，最高到传说；升级时在 `history` 加一行。没有次数门槛的不升。
4. `text --new` 只写出新增和升级的。没有就什么也不说。
5. **值得打扰用户的**只有：新的巧合或「对起来」，或者升到了史诗以上。其余的安静记进存档，等用户问。
6. 定时去查要用户自己说要才设。
