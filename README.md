# 华住 Booking.com 上线助手

版本 **v3.39**。在你自己的电脑上打开一个可见的 Chromium，进入已经登录的 Booking.com 酒店后台，按固定步骤核对并填写华住酒店的上线信息。

默认是试运行：只读取、只打印计划，不点保存。加上 `--write` 才会写入后台。

登录和 MFA 由你本人在浏览器里完成。脚本不保存账号和密码。登录状态留在本机目录 `~/.atour_booking_profile`（和亚朵助手共用）。这个目录不能提交到 GitHub。

GitHub 只用来存放这份代码。脚本必须在本机运行：它要看见浏览器、等你登录，也要在终端里粘贴酒店数据。

## 环境

- Python 3.9 或更高
- macOS 或 Windows（粘贴读取在 macOS 终端里可以自动结束；Windows 需要另起一行输入 `END`）

## 安装

```bash
python3 -m pip install -r requirements.txt
python3 -m playwright install chromium
```

Windows 把 `python3` 换成 `python`。

`pypinyin` 用来生成英文店名、地址、城市的拼音草稿。没装也能跑，英文要自己在终端里输入。

## 用法

```bash
# 只检查，不保存。运行后在终端粘贴酒店信息
python3 huazhu_booking_helper.py

# 正式写入
python3 huazhu_booking_helper.py --write

# 从文件读数据
python3 huazhu_booking_helper.py examples/sample_input.txt
python3 huazhu_booking_helper.py examples/sample_input.txt --write

# 只解析输入，不打开浏览器
python3 huazhu_booking_helper.py examples/sample_input.txt --check-input

# 离线看地址清理和英文草稿
python3 huazhu_booking_helper.py --translate-test 示例酒店 示例市示例路1号 示例

# 只跑某几步，或从第 N 步接着做
python3 huazhu_booking_helper.py --write --steps 15
python3 huazhu_booking_helper.py --write --steps 13,14
python3 huazhu_booking_helper.py --write --from 8

# 第 11、12 步只处理指定房型
python3 huazhu_booking_helper.py --write --rooms DT1
```

运行前终端会列出将要执行的步骤。你需要做的是：

1. 在脚本打开的浏览器里登录，并完成 MFA
2. 核对英文草稿，回车表示采用
3. 付款方式保存时输入 `y`
4. 终端里标了 ⚠ 的事项人工处理

运行中在终端输入 `p` 再回车（也可以输入 `pause`、`暂停`、`cmd+s`）会暂停当前步骤。你在浏览器里补完后：

- 回车：重新检查并继续当前这一步（已经对的不会重复改）
- `skip`：这一步按人工处理完，进入下一步
- `q`：终止

每家酒店跑完后，结果会写到「下载」文件夹：`huazhu_report_<BK ID>_<时间>.txt`。

## 会执行的步骤

第 6 步（营业执照）已删除，编号保持原样。第 15 步紧接在第 1 步后面执行。

| 步骤 | 做什么 |
| --- | --- |
| 1 | General info：英文店名/地址/城市、邮编、星级、住宿类型、入住离店时间，再写中文翻译 |
| 15 | Generate url，点 That's ok（等英文店名保存后再生成） |
| 2 | Internet policy |
| 3 | 付款方式（银联信用/借记、Visa、现金）和 CVC |
| 4 | Children policies |
| 5 | Important Information 的 Standard Phrases |
| 7 | 只检查 VAT / Sales Tax 是否为 6%，不改 Status |
| 8 | Invoicing details：核对发票抬头，并补 Legal City |
| 9 | Rate plans：只保留 BNRNBF / BNRBF2 |
| 10 | Room details：只保留数据里列出的房型 |
| 11 | 各房型 Edit：Custom name、房间数、床型、Children、Infants |
| 12 | Internal Room details：Local room name、床型，然后保存 |
| 13 | Room amenities：六项勾到 All rooms（已选则不动） |
| 14 | 点开 BNRNBF / BNRBF2，人工核对 Room types |

## 输入格式

一家酒店一组，空格、Tab、换行都可以。表头是：

```text
BK ID
店名
地址          （可以不写）
发票抬头
```

地址用来翻译英文地址、匹配邮编。没有地址时，表头就是 BK ID、店名、发票抬头。

房型行目前认三种写法，每行自动判断。推荐这种（没有 BK 房型 ID，运行时按房型名对应）：

```text
BK酒店ID  华住房型ID  英文名  中文名  房间数量  床型  面积  BNRNBF  BNRBF2
```

示例（虚构数据，只用来检查解析）：

```text
10000001
示例酒店
示例市示例路1号
示例酒店管理有限公司
10000001 DT1 Deluxe Twin Room 豪华双床房 10 2x 2*1.2m bed 28 20000001 20000002
```

床型 `2x 2*1.2m bed` 表示 2 张 1.2 米床。粘贴末尾单独一行 `END`，以及「【……】」说明文字，会被忽略。

多家酒店可以接在同一段文本里。BK ID 不能重复。某家没有房型表时，删除价格计划和房型的步骤会跳过。

## 放到 GitHub

本目录就是仓库内容：

- `huazhu_booking_helper.py`：主程序（版本号在文件里的 `VERSION`）
- `requirements.txt`：依赖
- `examples/sample_input.txt`：虚构示例
- `.gitignore`：排除浏览器配置、运行报告、营业执照

不要把 `~/.atour_booking_profile`、营业执照图片、含真实酒店数据的输入文件提交上去。

在 [github.com/new](https://github.com/new) 新建一个空仓库（不要勾选 README），然后在本目录执行：

```bash
git init
git add .
git commit -m "Add Huazhu Booking.com onboarding helper v3.39"
git branch -M main
git remote add origin https://github.com/BeeeyzaaaLI/huazhu-booking-helper.git
git push -u origin main
```

如果仓库名不是 `booking-helper`，把最后一行前面的地址换成你新建的仓库地址。
