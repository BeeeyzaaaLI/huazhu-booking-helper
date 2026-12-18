#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
v3.37：房型已基本设置好、只改名的批次——第 11、12 步进入编辑页后先看床型：已经有填好的床型就不改、不报错、不要求你手动选，
      读回核对也不再比较床型，只核对名字（Custom name / Local room name）和 Number of rooms；床型是空的才按表格填。

v3.35：General info 里店名/地址确认完后，终端会再让你手动输入星级数字（1-5，回车=采用默认），随 General info 一起保存。

v3.34 相对 v3.33：
  · 进入后台自动识别：网址有 BK ID、页面里出现 BK ID、或只有一个后台页面稳定 4 秒，都会自动认；不再需要回车/粘贴链接
    （仍保留：在终端粘贴后台网址再回车，脚本会在自己的浏览器里打开）。
  · 新增「暂停补充」：运行中在终端输入 p（或 pause / 暂停 / cmd+s）再回车 → 暂停当前步骤，你去浏览器里手动补充；
    回车 = 重新检查并继续当前这一步（已经对的不会重复改，页面会重新定位，不会找不到）；skip = 这一步按人工处理完，进下一步；q = 终止。
  · CVC：在「付款方式」弹窗里直接选 Yes（不再去别处找）。
  · 邮编：应用你给的新邮编文件（361 个地级行政区 + 省级默认邮编 + 县区库）；
    直辖市到区，其他省到地级市，匹配不到再用省级默认邮编兜底（会提醒核对）；港澳台仍用系统码 999077 / 999078 / 999079。
  · 交互优化：步骤计数 [3/14]；开始前列出将执行的步骤和你要做的事；运行完先给「一眼看结果」（✅/⚠），
    并把结果存成 Downloads 里的 huazhu_report_BK_时间.txt；新增 --from N（从第 N 步往后跑）；
    启动时检查 Python 版本（需 3.9+）和 pypinyin / playwright，缺了给出完整安装命令。

v3.33 相对 v3.32：
  · 删除营业执照这一步（原第 6 步）：不再打开 Hotel contracts，不上传、不删除、不 Approve 任何执照；其余步骤编号不变。
  · General info 里的 Zip code（内置《中国邮编表》）：按粘贴的地址 → 后台中文地址 → 店名 → 城市匹配并填入，
    运行时会打印「---- Zip code（内置邮编表）----」和匹配结果；后台已有不同的 6 位邮编不覆盖、只提醒；没匹配到提醒手动填。

v3.32 相对 v3.31：
  · 付款方式「找不到」：改成读取弹窗里所有勾选框/单选框的文字，按名称和同义词匹配
    （UnionPay credit/debit、Visa、Cash，也认 银联信用/借记、现金 等写法）；勾选框藏起来只显示文字的样式也能点。
  · 页面显示 “You only accept cash” 时，银行卡列表可能要先选「接受信用卡/借记卡」才出现：找不到时会先尝试点开它再找。
  · 还找不到时，终端会列出弹窗里实际能看到的所有选项（☑/☐），并导出页面结构，方便定位。

v3.31 相对 v3.30：
  · 新增 Generate url 一步（参考亚朵）：打开 hoffice 的 generate_url 页面 → 点 Thats ok（会先问你确认一次）；
    页面上找不到就退回 Internal → Hotel config → Generate url。编号是 15，但运行时紧接在第 1 步（General info）之后，
    因为要等英文店名保存好再生成网址。只跑这一步：python3 huazhu_booking_helper.py --write --steps 15

v3.30 相对 v3.29：
  · 去掉「切换 Status → Ready to open（备注 P wants to be ob.）」和「untick 下方小框」，状态保持原样不动。
    第 7 步现在只检查 General info 里的 VAT / Sales Tax 是不是 6%（只读，不改任何东西）。步骤编号不变，--steps 照旧。

v3.29 相对 v3.28：
  · 修复「没点到 Status 下拉框或备注框」：改用 Playwright 直接找含 Ready to open 选项的下拉框，选完后再重新找备注框
    （备注框可能选完才出现/刷新）；当前 Status 是 Being built 等也能处理（会先确认）。
  · Invoicing details 新增 Legal City：按发票抬头（公司名）读取城市并填入，如 上海嘉际酒店管理有限公司 → 上海。
    抬头已经一致时也会补填 Legal City；Legal City 已有不同内容不覆盖，只提醒；读不出城市时提醒手动填。

v3.28 相对 v3.27：
  · 修复 Internet / 付款方式「点了 Edit 但没打开」：上一版可能点到了包着按钮的整行 div（点在空白处）。
    现在只选最里面的真正按钮（优先 button）；点完核对编辑窗口确实打开，没打开就依次换：JS 点击 → 强制点击 → 下一个候选。

v3.27 相对 v3.26：
  · 付款方式「未找到付款方式的 Edit」：Edit 的查找改成「按区块标题就近找」（Guest payment methods / payment）——
    button、链接、span、div 写法都认；找不到会往下滚动并重试 4 次，最后才退回按序号点。Internet 步骤同样受益。
  · General info（参考 adhoc 最新版）：
      - 后台 Property name / Address / City 已经是英文时，不再跳过：英文保持不动，
        中文店名/地址取你粘贴的数据（城市从地址里取，如 上海市），照样填进 Hotel texts（Save + Back）；终端里回车确认或改。
      - 新增 Zip code（内置邮编表自动填）、星级读取（Bookings rating，-- Select the rating -- 视为未设置）、Accommodation type = Hotel。

v3.26 相对 v3.25：
  · 修复「分两次粘贴」读取失败：先粘贴表头（没带换行）、再粘贴房型行时，发票抬头会和下一行的 BK ID 粘在一起
    （…有限公司17801610 DT1…），导致把房型行当成表头、报「读到的是：15」。
    现在：① 每段粘贴停顿后自动补换行；② 解析时即使已经粘在一起也会拆开；③ 误粘贴进来的脚本提示文字（括号里的「目前只读到酒店信息…」）自动忽略。
  · 「【…】」说明文字只在有结尾的】时才删除，不会误删开头的内容。

v3.25 相对 v3.24：
  · 启动时、粘贴之前就打印脚本版本；数据读取失败时，错误信息里带上没识别的那一行和脚本版本，方便判断是不是运行了旧文件。
  · 解析逻辑与 v3.24 相同（已用终端粘贴方式端到端测试过：你贴的 7 行房型数据 + 末尾 end + 误粘贴的报错文字都能读）。

v3.24 相对 v3.23：
  · 房型行新增第三种写法（现在新旧共 3 种，每行自动判断）：
      BK酒店ID、华住房型ID（DT1 / PKX1 / DTS0…）、英文名、中文名、房间数量、（入住人数留空）、床型、面积、BNRNBF、BNRBF2
    例：17801610 DT1 Deluxe Twin Bed Room 豪华双床房 15  2x 2*1.2m bed 30 71518563 71546138
    这种写法没有 BK房型ID：同样在第 10/11/12 步按房型名到后台对应；房型代码用你给的（DT1…），--rooms DT1 可用。
  · 粘贴末尾的单独一行 end、以及「【以下是表格顺序：…】」这类说明文字会自动忽略，不再导致读取失败。
  · 床型 2x 2*1.2m bed = 2 张 1.2 米床（Single × 2）。

v3.23 相对 v3.22：
  · 表头新增可选的「地址」一行：BK ID、店名、地址、发票抬头（也兼容没有地址的旧写法：BK ID、店名、发票抬头）。
    例：17801610 / 上海虹桥国展中心美仑酒店 / 上海市闵行区纪翟路988号 / 上海嘉际酒店管理有限公司
  · 粘贴的地址用来：① 翻译英文/中文地址的来源（去掉省市区只留道路门牌）；② 营业执照 Domicile 地址比对。
    和后台现有中文地址不一致时会提醒；没提供地址时仍沿用后台现有地址。

v3.22 相对 v3.21（同时支持新旧两种房型数据）：
  · 旧版（一个房型一行 11 项）：BK酒店ID、华住房型ID、中文名、英文名…、BK房型ID、数量、人数、床宽、面积、BNRNBF、BNRBF2。
  · 新版（8 项，竖着粘贴也行）：BK酒店ID、英文名、中文名、房间数量、床型（如 1x 2*1.8m bed,1x 2*1.2m bed）、面积、BNRNBF、BNRBF2。
    新版没有「华住房型ID / BK房型ID / 入住人数」：房型代码自动记为 R1、R2…；BK房型ID 在第 10/11/12 步开始时，
    按房型名（英文或中文，整行完全一致且唯一）到 Property → Room details 页面对应；对不上或重名的房型
    会提示并跳过（删除/编辑都不做），不会乱改；入住人数不再核对。
  · 床型英文写法：「1x 2*1.8m bed」= 1 张 1.8 米宽的床（长*宽取较小的）→ Large Double；sofa / bunk 也认。
  · 新版数据前面可以没有「店名、发票抬头」：直接从 BK ID 房型行开始也行，运行时会问店名和发票抬头。
  · 两批数据可以混着粘贴（每行自动判断新/旧格式）。

v3.21 相对 v3.20：
  · Hotel contracts 的 Optional Licence(s) 下多余的其他执照不再自动删除：只列出并写进“需要你关注的事项”，留给人工处理。
    （Business licence 地址不一致时删除原执照并上传华住集团执照的流程不变。）

华住集团 Booking.com 后台上线助手 v3.16（基于亚朵 v2.36 的通用层）

v3.16 相对 v3.15：
  · 新增第 13 步：Room amenities（亚朵流程：每个设施按英文名找到那一行，看 All rooms 是否已选）。
    六项：Trash can、Air-conditioning、Toilet paper、Shampoo、Conditioner、Slippers。
    华住大部分已设置好：已选的只打印；没选的才点 All rooms，最后统一 Save，刷新读回核对。
    判断不出选没选的项目不会乱点，会把该行的页面代码打印出来并提示你。
    进入方式：当前页面已经是 Room amenities 就直接用；否则依次找 当前页链接 → Property 菜单 → Property 菜单里的 Room details 页上的 Room amenities；都不行才暂停。
  · 新增第 14 步：Rates & Availability → Rate plans：BNRNBF、BNRBF2 两个计划各点开左边小箭头，
    读 Room types 列表，核对是不是匹配值里的 6 个房型（中文名或英文名都认）。
  · 只跑这两步：python3 huazhu_booking_helper.py --write --steps 13,14


v3.15 相对 v3.14（修第 12 步点错房型的严重问题）：
  · 根因：第 12 步每次只告诉页面「找这一个房型」，找行时一路往上爬到了整张表，结果点到的永远是表里第一个 edit
    （Double Room / 1638256111），后面所有房型其实都在改同一个房型。所以运行里看到「已有 Local room name」，
    但你去检查其它房型是空的；而 1638256111 被写上了「高级双床房」（PT1 的名字）——重跑本步骤会把它改回正确值。
  · 现在：① 一次把全部房型都交给页面定位，行取所在的表格行 tr；② 点完 Edit 后核对页面标题
    “Edit room: xxx” 是不是这个房型的英文名，对不上就跳过、不保存。
  · 床型以表格数据为准：目标床型填成表格的数量，其它床型清成 0（不再「已有就不动」）。
  · Local room name 也以表格中文名为准：和表格不同就改成表格值（会先打印原来的值）。


v3.14 相对 v3.13（按 Internal 编辑页截图修）：
  · 修复第 12 步没写上 Local room name：Internal 的编辑页是老式表格（左列文字 Local room name，右列输入框），
    之前只在 label/span/div 里找文字，找不到这个输入框。现在也认表格单元格（td/th），并多加一种「同一行 tr 里的输入框」的找法。
  · Local room name 右边的语言下拉（截图里是 Chinese）：不是 Chinese 时会改成 Chinese，再填中文房型名。
  · 填完立刻读回输入框的值并打印；读不到输入框就暂停并导出页面结构，不再静默继续。


v3.13 相对 v3.12：
  · 新增第 12 步：Internal → Room details：每个房型点 Edit，检查 Local room name 和下面的 Type of bedding 是否已填写：
      - Local room name 为空 → 填匹配值里的中文房型名；已有内容 → 不改，只打印
      - Type of bedding 全是 0/空 → 按匹配值床宽填（c1_t1 Single / c1_t2 Double / c1_t6 Large Double / c1_t3 Extra large Double …）；
        已填 → 不改，和匹配值对不上只提示
      - 往下找到 Save 并点击（页面弹出确认框会自动确认）；保存后重新打开读回核对
    第 11 步的 --rooms 参数对第 12 步同样有效。
  · 只跑这一步：python3 huazhu_booking_helper.py --write --steps 12


v3.12 相对 v3.11：
  · 按匹配值实际数据填写，不再管「房间数合计是否超过酒店总房数」（不再提示这一项）。
  · 新增 --rooms 参数：第 11 步只处理指定房型，例如 --rooms DR1 或 --rooms 1638256111（可写多个，逗号分隔）。
  · 保存后读回不一致时，多等几秒再读一次（避免后台还没刷新就判失败）。
  · 点 Continue 后，把页面上被标红/校验不通过的输入框名字也打印出来，方便看清为什么没保存。


v3.11 相对 v3.10（按第一次真实运行的结果修）：
  · 修复床型下拉选不上：编辑页上方的 Room type / Room name 下拉里也有 Single/Double 字样，被误当成床型下拉，
    导致按序号找不到真正的床型下拉。现在只认选项里带「xx-xx cm」「Bunk / Sofa / Futon」的下拉，并且按读到的实际编号去选；
    选完床型后页面重绘也会重新定位 Number of beds 下拉。
  · 点 Continue 后如果页面报错（如 Please select the number of beds），不再往下假装保存成功：
    暂停让你在浏览器里处理，并把这个房型标为需处理；不再把 “Forgot to add a photo” 这类提醒当成保存提示。
  · 床型没选对时，不再去点 Continue（避免用不完整的数据去保存）。


v3.10 相对 v3.9（按真实页面截图改第 11 步）：
  · Bed options：页面是「Standard arrangement」里两个下拉——左边 What kind of beds（如 Single bed / 90-130 cm wide），
    右边 Number of beds；脚本按床宽选对应的床型、再选数量；有两种床就点 Add another bed 加一行。保存后读回这两个下拉核对。
  · Children / Infants：先点下面的 Show advanced view 展开，再把 Max. number of children、
    Max. number of infants 的 + 各点到变灰（Total number of guests 和 Max. number of adults 不动，只打印出来给你核对）。
  · 保存：点页面底部的 Continue；如果点完还停在同一页，再找 Save。


v3.9 相对 v3.8：
  · 新增第 11 步：Property → Room details → 每个房型点 Edit，按匹配值表设置：
      - Custom name = 匹配值里的中文房型名；Number of rooms = 房间数量
      - 往下拉到 Bed options：按「床宽」换算成后台床型并填数量（90-130cm Single / 131-150 Double /
        151-180 Large Double / 181-210 Extra large Double；括号里写沙发床的按 Sofa Bed）
      - 再往下拉 Children、Infants：各自一直点右边的 +，直到变灰点不动（同亚朵）
      - 点 Continue / Save 保存；保存后重新打开该房型，读回核对 Custom name、房间数、床型
    第一个房型保存前会停下来让你看（y 保存；之后可选择其余房型自动保存）。
  · 只跑这一步：python3 huazhu_booking_helper.py --write --steps 11


v3.8 相对 v3.7：
  · 粘贴识别改进：只粘贴了酒店信息（BK ID、店名、发票抬头）那一行时不会开始读取；
    要等房型匹配值表也粘贴进来、每家都有房型数据，才自动结束并一起读取。
    （确实没有房型表的酒店：粘贴后另起一行输入 END。）
  · 新增第 10 步：Property → Room details：以匹配值表里的「BK房型ID」为准（这家是尾号 06～11 共 6 个），
    删除本店其余的房型（如尾号 01～05），删除前列清单让你确认一次，删完刷新核对只剩表里的房型。

v3.7 相对 v3.6：
  · 步骤编号调整：7 = 状态切到 Ready to open（新增）；8 = Invoicing details；9 = Rate plans。
  · 新增第 7 步（营业执照审查完之后）：General info 页往下找 Status，下拉选 Ready to open，
    Status change remarks 写「P wants to be ob.」，向下滚动 Save；刷新核对状态已是 Ready to open；
    再把状态下方已勾选的小框取消勾选（untick），Save，刷新核对确实是未勾选。
    （从 Parked business 切到 Ready to open 一律用这一句备注。）
  · Rate plans 删除：每次点 Delete 后多等几秒再刷新，删完再等几秒、刷新，核对页面上只剩 BNRNBF / BNRBF2 两个。

v3.6 相对 v3.5：
  · 输入除了「BK ID、店名、发票抬头」外，可以再跟上【匹配值】房型表（每个房型 11 项：
    BK酒店ID、华住房型ID、中文名、英文名、BK房型ID、房间数量、入住人数、床宽、面积、BNRNBF 价格计划ID、BNRBF2 价格计划ID）。
    房型表会解析并保存，后面的房型步骤会用到；BNRNBF / BNRBF2 两列的 ID 就是要保留的价格计划。
  · 新增第 8 步：Rates & Availability → Rate plans：只保留 BNRNBF、BNRBF2 两个价格计划，
    其余价格计划逐个「点小箭头展开 → 右下角红色 Delete → 确认」删除（删除前列清单让你确认一次）。
  · 新增 --steps 参数：只跑指定步骤，例如只跑第 8 步：--steps 8

v3.5 相对 v3.4：
  · 修复 Internal 菜单找不到链接（Standard Phrases / Hotel contracts / Invoicing details 都走这条路）：
    先滚到页面顶部再点 Internal，等菜单展开（最多 4 秒）再找；还是找不到就先回到 General info 页面，
    重新点 Internal 再找一次；找链接时同时试 link / 文字 / a 标签三种方式。
  · 新增第 7 步：Internal → Finance → Invoicing details：读 Company name for invoicing 当前选中的公司名，
    与你输入的「发票抬头」一致 → 不动；不一致 → 点 Other，在下方输入框填发票抬头，向下滚动找到 Save 保存，保存后读回核对。

v3.4 相对 v3.3：
  · 修复「找不到 View」：Hotel contracts 页里 Business licence 那一行的 View / Delete 不一定是 <tr><a>，
    现在按「同一视觉行」定位（与 Business licence 名称在同一水平带上的 View / Delete 文字），
    任何标签（a / span / button / 合并成 "View Delete" 的文字）都能点到。
  · 新增：Hotel contracts 下方 Optional Licence(s) 里如果还有其他文件，列出后（你确认一次）全部 Delete。

v3.3 相对 v3.2：
  · 所有「找不到 Save / Submit / Approve 等按钮」的地方（Internet policy、付款方式、Children policies、
    Standard Phrases、Hotel texts、营业执照 Submit/Approve 等），先向下滚动页面（含弹窗内部）继续找，
    还找不到再向上找，最后才暂停让你手动点。
  · 营业执照流程重写：
      - 脚本自己上传的华住集团执照：提交后回 Hotel contracts → View → Approve，不再核对地址。
      - 原有执照：View 读出 Domicile/Business premises，与 General info 的（中文）地址比对：
          · 一致 → 不删，直接在 View 页 Approve；
          · 不一致 → 终端让你确认后 Delete 原有执照 → 上传华住集团执照 → View → Approve；
          · 原有执照本身就是华住集团执照 → 直接 Approve。
      - 没有执照（N/A）→ 上传华住集团执照 → View → Approve。
      - Approve / Delete 后会回到 Hotel contracts 读回该行状态做核对。

v3.2 相对 v3.1：
  · 新增 Children policies：Property policies 页的 Children policies 卡片若不是
    「Children of any age are allowed」，点 Edit，在「Children policies and occupancy」页选 Yes（再保存）。
  · 营业执照步骤：View 里是 N/A（没有执照）时，自动 Property → General info & property status →
    往下找 Business licence 的 Add → 按华住固定模版填写 → 上传执照图片 → 你确认后 Submit：
      名称 汉庭星空（上海）酒店管理有限公司 ｜ 法定代表人 何晖 ｜ 住所 中国（上海）自由贸易试验区浦东大道2123号3层F33
      勾选第 1、2、4 个框 ｜ Type 选第一个 limited liability company ｜ 代码 91310000785850071G ｜ 期限 long term
    执照图片：--licence-image 路径；不写则在当前文件夹/下载/桌面/文档里找「汉庭星空营业执照*.png」。
    （Add 表单我还没见过，字段按标签识别；识别不全会暂停并导出页面结构；提交前一定会让你确认。）

v3.1 相对 v3.0：
  · 第 1 步顺序调整：先把【英文】写进 General info 并保存，再点 translate 的「+」填【中文】并 Save + Back。
  · 新增 Internet policy、Guest payment methods（沿用亚朵做法；付款方式保存前需你确认）。
  · 新增第 4 步：Internal 菜单 → Important Information - Standard Phrases：
    勾选「This property reserves the right to release the room after」，时间设成 18:00，点 Save standard phrases。
  · 新增第 5 步（只读，不修改）：Internal 菜单 → Hotel contracts → Business licence 点 View →
    读出 Domicile/Business premises，并在终端和最后汇报里输出给你。
  · 打开 Standard Phrases / Hotel contracts 页面时，脚本会点左上角 Internal 菜单找链接，并把页面网址打印出来，
    之后可以改成网址直达。

v3.0 相对亚朵 v2.36 的改动（按你的说明）：
  · 输入改为 3 项：BK ID、店名、发票抬头（发票抬头本步骤不用，先读入保存，后面步骤再用）。
  · 第 1 步（取代「邮编」）：General info
      1) 读取 Property name / Address / City 里现有的中文；
      2) 地址去掉省、市、区，只留道路和门牌号（如 科华北路24号）；
      3) 点 translate 下方的「+」→ 新窗口 Hotel texts → Language 选 Chinese →
         填 Hotel name / Address / City（中文）→ Save + Back；
      4) 回到 General info，把 Property name / Address / City 改成英文
         （脚本先给英文草稿，终端里回车确认，或输入你要用的英文）；
      5) 勾选 Estimated by Booking.com；
      6) Check-in：from 14:00，until 选最上面的 Select time；
         Check-out：from 选最上面的 Select time，until 12:00；
      7) 保存，并重新载入读回核对。
  · 华住无需邮编，所以不碰 Zip code。
  · 已删除：Generate url、Add new account（建账户）、最后一步 Internal rates/room。
  · 其余步骤（联系人、房型、设施）还没加入，等你确认差异后再加。

用法：
  python3 huazhu_booking_helper.py                 只检查，不保存（运行后粘贴酒店信息）
  python3 huazhu_booking_helper.py --write         正式写入
  python3 huazhu_booking_helper.py data.txt [--write]
  python3 huazhu_booking_helper.py --check-input   只解析输入，不打开浏览器
  python3 huazhu_booking_helper.py --translate-test 你好成都科华北路四川大学酒店 四川省成都市武侯区科华北路24号 成都
                                                         离线测试：地址清理 + 英文草稿

输入格式（一家一组，空格/Tab/换行分隔都可以）：
  16382561
  你好成都科华北路四川大学酒店
  成都虎虎易涵酒店管理有限公司

安装：python3 -m pip install playwright pypinyin && python3 -m playwright install chromium
（pypinyin 用来生成英文拼音草稿；没装也能跑，只是英文要你自己在终端里输入）

说明：浏览器可见；登录、MFA 由你本人完成，脚本不保存登录凭证。
"""
import argparse
import io
import json
import os
import re
import shutil
import subprocess
import sys
import time
import unicodedata
from pathlib import Path
from urllib.parse import unquote, urlencode, urlparse

VERSION = "v3.39"
BK = ""
CONFIG = {}
CS_DETAILS = ""
ADMIN = "https://admin.booking.com/hotel/hoteladmin/extranet_ng/manage/"
PROFILE_BASE = Path.home() / ".atour_booking_profile"      # 与亚朵共用登录状态；两个终端同时跑会自动用 _2、_3…
PROFILE_DIR = PROFILE_BASE
DEBUG_DIR = Path.home() / "Downloads"

# 后台页面网址（ses 运行时自动读取）。后面步骤的页面再往这里加。
PAGES = {
    "general_info": ("internal.html", {"page": "internal_general_info"}, r"General info|Property name"),
    "policies": ("property_policies.html", {}, r"Polic|Internet|payment"),
}
BASE_PAYMENTS = ["UnionPay credit card", "UnionPay debit card", "Visa", "Cash"]   # 付款方式最低必选（同亚朵）

SUMMARY, REPORT, MANUAL, DEBUG_FILES = {}, [], [], []
DRY_RUN = True
ROOMS_ONLY = None        # None = 全部房型；否则是 {房型代码/BK房型ID} 集合（第 11 步用）
STEPS = None            # None = 全部步骤；否则是要跑的步骤号集合
STATE = {"page": None, "step": "", "ses": ""}
LOGIN_RESULT = {"name": ""}

CJK = r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]"


# ================= 输入解析 =================
def clean_cell(value):
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", str(value or ""))).strip()


ROOM_CODE_RX = r"[A-Za-z][A-Za-z0-9]{0,7}"


def parse_rooms_old(toks, i, bk_id):
    """从 toks[i] 开始读房型行（每行：BK酒店ID 华住房型ID 中文名 英文名… BK房型ID 数量 人数 床宽 面积 BNRNBF BNRBF2）。
    返回 (rooms, 下一个位置)"""
    rooms = []
    while i < len(toks) and toks[i] == bk_id and i + 1 < len(toks) and re.fullmatch(ROOM_CODE_RX, toks[i + 1]):
        j = i + 1
        code = toks[j]
        cn = toks[j + 1] if j + 1 < len(toks) else ""
        j += 2
        eng = []
        while j < len(toks) and not re.fullmatch(r"\d{9,12}", toks[j]):
            eng.append(toks[j])
            j += 1
        if j + 6 >= len(toks):
            raise ValueError(f"房型 {code} 的数据不完整（需要：BK房型ID、房间数量、入住人数、床宽、面积、BNRNBF ID、BNRBF2 ID）")
        rid, cnt, adults = toks[j:j + 3]
        # 床宽可能有多张床（逗号/空格分隔后变成多个词）：从 j+3 起，找到「面积 + 两个价格计划ID」，中间都算床宽
        k = None
        for kk in range(j + 4, len(toks) - 2):
            if (re.fullmatch(r"\d+(\.\d+)?", toks[kk]) and re.fullmatch(r"\d{5,12}", toks[kk + 1])
                    and re.fullmatch(r"\d{5,12}", toks[kk + 2])
                    and (kk + 3 >= len(toks) or re.fullmatch(r"\d{6,12}", toks[kk + 3]))):
                k = kk
                break
        if k is None or not (rid.isdigit() and cnt.isdigit() and adults.isdigit()):
            raise ValueError(f"房型 {code} 的数据列对不上（读到：{' '.join(toks[j:j + 8])}）")
        bed = " ".join(toks[j + 3:k])
        area, rp1, rp2 = toks[k:k + 3]
        rooms.append({"code": code, "cn": cn, "en": " ".join(eng), "bk_room_id": rid, "count": int(cnt),
                      "adults": int(adults), "bed": bed, "area": area, "bnrnbf": rp1, "bnrbf2": rp2})
        i = k + 3
    return rooms, i


def parse_room_new(toks, i, bk_id):
    """新版一行一个房型：BK酒店ID、英文名、中文名、房间数量、床型（如 1x 2*1.8m bed,1x 2*1.2m bed）、面积、BNRNBF、BNRBF2
    没有：华住房型ID、BK房型ID、入住人数（BK房型ID 之后运行时按房型名去后台页面匹配）。返回 (room, 下一个位置) 或 None"""
    if not (i + 1 < len(toks) and toks[i] == bk_id):
        return None
    j = i + 1
    code = ""
    # 第三种写法：BK酒店ID、华住房型ID（如 DT1、PKX1、DTS0：字母+数字）、英文名、中文名、数量、[入住人数留空]、床型、面积、BNRNBF、BNRBF2
    if re.fullmatch(r"[A-Za-z]{1,6}\d{1,3}", toks[j]) and j + 1 < len(toks) and not re.search(CJK, toks[j + 1]) \
            and not re.fullmatch(r"\d+", toks[j + 1]):
        code = toks[j]
        j += 1
    eng = []
    while j < len(toks) and not re.search(CJK, toks[j]) and not re.fullmatch(r"\d+", toks[j]):
        eng.append(toks[j])
        j += 1
    if not eng or j >= len(toks) or not re.search(CJK, toks[j]):
        return None
    cn = toks[j]
    j += 1
    if j >= len(toks) or not re.fullmatch(r"\d{1,3}", toks[j]):
        return None
    cnt = toks[j]
    j += 1
    for k in range(j + 1, len(toks) - 2):        # 找「面积 + 两个价格计划ID」，中间都算床型
        if (re.fullmatch(r"\d+(\.\d+)?", toks[k]) and re.fullmatch(r"\d{5,12}", toks[k + 1])
                and re.fullmatch(r"\d{5,12}", toks[k + 2])
                and (k + 3 >= len(toks) or toks[k + 3] == bk_id or re.fullmatch(r"\d{6,12}", toks[k + 3]))):
            bed = " ".join(toks[j:k])
            if not re.search(r"\d", bed):
                return None
            return ({"code": code, "cn": cn, "en": " ".join(eng), "bk_room_id": "", "count": int(cnt), "adults": None,
                     "bed": bed, "area": toks[k], "bnrnbf": toks[k + 1], "bnrbf2": toks[k + 2]}, k + 3)
    return None


def parse_rooms(toks, i, bk_id):
    """同时支持两种房型行：
    旧版：BK酒店ID 华住房型ID 中文名 英文名… BK房型ID 数量 人数 床宽 面积 BNRNBF BNRBF2
    新版：BK酒店ID 英文名 中文名 数量 床型 面积 BNRNBF BNRBF2
    每一行先试新版（结构很严格），不行再按旧版读。返回 (rooms, 下一个位置)"""
    rooms = []
    while i < len(toks) and toks[i] == bk_id:
        got = parse_room_new(toks, i, bk_id)
        if got:
            r_, i = got
            r_["code"] = r_["code"] or f"R{len(rooms) + 1}"
            rooms.append(r_)
            continue
        if not (i + 1 < len(toks) and re.fullmatch(ROOM_CODE_RX, toks[i + 1])):
            break
        more, i = parse_rooms_old(toks, i, bk_id)       # 旧版一次读一行（循环在里面）
        rooms += more
    return rooms, i


def parse_hotels(text):
    """每家：BK ID、店名、发票抬头；后面可以跟【匹配值】房型表（每个房型 11 项）。返回 [dict]"""
    text = unicodedata.normalize("NFKC", text.replace("\ufeff", ""))
    text = re.split(r"(?im)^\s*end\s*$", text)[0]                  # 单独一行 end 之后的内容（含误粘贴的报错/说明）不读
    text = re.sub(r"(?im)\s+end\s*$", "", text)
    text = re.sub(r"[；;。]?\s*【[^】]*】", "", text)               # 去掉「【以下是表格顺序：…】」这类说明（必须有结尾的】才删）
    text = text.replace("【", " ").replace("】", " ")
    text = re.sub(r"\(目前只读到[^)]*\)|\(内容还不完整[^)]*\)|\(已读取完整信息[^)]*\)", " ", text)   # 误粘贴进来的脚本提示
    # 前一段粘贴没带换行时，发票抬头会和下一行的 BK ID 粘在一起（…有限公司17801610 DT1…）→ 拆开
    text = re.sub(rf"({CJK})(\d{{6,12}})(?=\s)", r"\1 \2", text)
    text = re.sub(r"[。.]?\s*分别是.*$", "", text, flags=re.M)      # 去掉粘贴时带进来的说明文字
    text = re.sub(r"[，,、;；]", " ", text)
    toks = [t.strip("。.") for t in text.split()]
    toks = [t for t in toks if t]
    out, i = [], 0
    while i < len(toks):
        if not re.fullmatch(r"\d{6,12}", toks[i]):
            raise ValueError(f"这里应该是 BK ID（6-12 位数字），读到的是：{toks[i]}（前面这一行没能识别成房型行：{' '.join(toks[max(0, i - 14):i + 1])}）［脚本版本 {VERSION}］")
        rooms0, i0 = parse_rooms(toks, i, toks[i])
        if rooms0:      # 没有「店名、发票抬头」，直接就是房型行（新批次可能这样粘贴）→ 店名/发票抬头运行时再问
            h = {"bk_id": toks[i], "hotel_name": "", "address": "", "invoice_title": "", "rooms": rooms0}
            i = i0
            out.append(h)
            continue
        # 表头：BK ID 后面连续的非纯数字词 = 店名、[地址]、发票抬头（地址是新增的可选一行）
        k = i + 1
        while k < len(toks) and not re.fullmatch(r"\d+", toks[k]):
            k += 1
        head = toks[i + 1:k]
        if len(head) < 2:
            raise ValueError(f"BK ID {toks[i]} 后面需要依次跟着：店名、[地址]、发票抬头（或直接是房型行）；读到的是：{' '.join(toks[i:i + 8])}")
        h = {"bk_id": toks[i], "hotel_name": head[0], "address": " ".join(head[1:-1]), "invoice_title": head[-1], "rooms": []}
        i = k
        h["rooms"], i = parse_rooms(toks, i, h["bk_id"])
        out.append(h)
    if not out:
        raise ValueError("没有读到酒店信息")
    ids = [h["bk_id"] for h in out]
    if len(set(ids)) != len(ids):
        raise ValueError("BK ID 有重复")
    return out


# ================= 地址清理 / 英文草稿 =================
def clean_address(addr):
    """去掉省、市、区（县），只留道路和门牌号：四川省成都市武侯区科华北路24号 → 科华北路24号"""
    s = re.sub(r"\s+", "", unicodedata.normalize("NFKC", str(addr or "")))
    s = re.sub(r"^中国|^中华人民共和国", "", s)
    for rx in (r"^[\u4e00-\u9fff]{2,8}?(?:省|自治区|特别行政区)",
               r"^[\u4e00-\u9fff]{1,8}?(?:自治州|地区|盟|市)",
               r"^[\u4e00-\u9fff]{1,6}?(?:新区|区|县|旗|市)"):
        m = re.match(rx, s)
        if m and not re.search(r"[路街巷号\d]", m.group(0)):   # 前缀里出现道路字样，说明匹配错了，不删
            s = s[m.end():]
    return s


CITY_EN = {"西安": "Xi'an", "吉林": "Jilin", "长安": "Chang'an", "兖州": "Yanzhou"}
BRANDS = {   # 华住品牌：中文 → (英文, 后面是否接 Hotel)；不全，可自行补充，终端里也能改
    "城市便捷": ("City Comfort Inn", ""), "花间堂": ("Blossom House", ""), "汉庭": ("Hanting", "Hotel"),
    "全季": ("Ji", "Hotel"), "你好": ("Ni Hao", "Hotel"), "海友": ("Hi Inn", ""), "星程": ("Starway", "Hotel"),
    "宜必思": ("Ibis", "Hotel"), "漫心": ("Manxin", "Hotel"), "桔子": ("Orange", "Hotel"),
    "美居": ("Mercure", "Hotel"), "诺富特": ("Novotel", "Hotel"), "禧玥": ("Joya", "Hotel"),
    "怡莱": ("Elan", "Hotel"), "康铂": ("Campanile", "Hotel"),
}
HOTEL_WORDS = {"酒店": "Hotel", "宾馆": "Hotel", "旅馆": "Hotel", "旅店": "Hotel", "客栈": "Inn", "公寓": "Apartment"}
ROADS = {"大道": "Avenue", "大街": "Street", "路": "Road", "街": "Street", "巷": "Lane", "道": "Road", "步行街": "Pedestrian Street"}
LANDMARKS = {"大学": "University", "学院": "College", "医院": "Hospital", "火车站": "Railway Station",
             "高铁站": "High-speed Railway Station", "地铁站": "Metro Station", "汽车站": "Bus Station",
             "机场": "Airport", "广场": "Square", "公园": "Park", "博物馆": "Museum", "体育馆": "Stadium"}
DIRS = {"东": "East", "西": "West", "南": "South", "北": "North", "中": "Middle"}
SEG_RX = re.compile(r"(.+?)(步行街|大道|大街|火车站|高铁站|地铁站|汽车站|博物馆|体育馆|大学|学院|医院|机场|广场|公园|路|街|巷|道)")


def _pinyin_fn():
    try:
        from pypinyin import lazy_pinyin
        return lazy_pinyin
    except ImportError:
        raise RuntimeError("未安装 pypinyin（python3 -m pip install pypinyin）")


def _py(chunk):
    """中文 → 首字母大写的拼音（连写，如 科华 → Kehua）；非中文原样保留"""
    fn = _pinyin_fn()
    out = []
    for m in re.finditer(rf"{CJK}+|[^\u3400-\u9fff\uf900-\ufaff]+", chunk):
        t = m.group(0)
        if re.match(CJK, t):
            out.append("".join(fn(t)).replace("ü", "u").capitalize())
        elif t.strip():
            out.append(t.strip())
    return " ".join(out)


def en_segments(s):
    """道路/地标部分 → 英文：科华北路四川大学 → Kehua North Road Sichuan University"""
    parts, pos = [], 0
    for m in SEG_RX.finditer(s):
        name, suf = m.group(1), m.group(2)
        pos = m.end()
        if suf in ROADS:
            d = ""
            if len(name) >= 2 and name[-1] in DIRS:
                d, name = DIRS[name[-1]], name[:-1]
            parts.append(" ".join(x for x in (_py(name), d, ROADS[suf]) if x))
        else:
            parts.append(f"{_py(name)} {LANDMARKS[suf]}")
    if s[pos:]:
        parts.append(_py(s[pos:]))
    return " ".join(parts)


def en_city(city_cn):
    c = re.sub(r"\s+", "", city_cn or "")
    c = re.sub(r"(?<=.{2})市$", "", c)
    return CITY_EN.get(c) or _py(c)


def en_address(addr_cn):
    s = clean_address(addr_cn)
    m = re.search(r"(\d+(?:-\d+)?)号", s)
    head = s[:m.start()] if m else s
    road = en_segments(head)
    if m:
        extra = s[m.end():]
        return " ".join(x for x in (f"No. {m.group(1)}", road, _py(extra) if extra else "") if x)
    return road


def en_name(name_cn, city_cn):
    s = re.sub(r"[()（）\[\]【】\s]+", "", name_cn or "")
    brand, hotel_word = "", "Hotel"
    for b in sorted(BRANDS, key=len, reverse=True):
        if s.startswith(b):
            brand, hotel_word = BRANDS[b]
            s = s[len(b):]
            break
    for w, e in HOTEL_WORDS.items():
        if w in s:
            s = s.replace(w, "", 1)
            if not brand:
                hotel_word = e
            break
    s = re.sub(r"店$", "", s)
    city = re.sub(r"(?<=.{2})市$", "", re.sub(r"\s+", "", city_cn or ""))
    city_en = ""
    if city and s.startswith(city):
        s, city_en = s[len(city):], en_city(city)
    rest = en_segments(s) if s else ""
    parts = [brand, hotel_word if brand else "", city_en, rest, "" if brand else hotel_word]
    return " ".join(x for x in parts if x)


def english_drafts(name_cn, addr_cn, city_cn):
    try:
        return {"name": en_name(name_cn, city_cn), "address": en_address(addr_cn), "city": en_city(city_cn)}
    except RuntimeError as e:
        print(f"  （{e}；英文草稿留空，请在终端里自己输入）")
        return {"name": "", "address": "", "city": ""}


# ================= 通用工具（沿用亚朵） =================
class ResumeStep(BaseException):
    """人工暂停后要求「重新检查并继续这一步 / 跳过这一步」。继承 BaseException，不会被各处的 except Exception 吞掉"""


INTERRUPT = {"on": False, "busy": False, "t": 0.0}
PAUSE_CMDS = {"p", "pause", "暂停", "cmd+s", "command+s", "ctrl+s", "cmds", "⌘s", "stop", "停"}
_WIN_BUF = []
RECOVER = {"fn": None}


def _poll_line():
    """不阻塞地读终端里用户敲的一行（没有就返回 None）。Mac/Linux 用 select，Windows 用 msvcrt"""
    try:
        if os.name == "nt":
            import msvcrt
            while msvcrt.kbhit():
                ch = msvcrt.getwche()
                if ch in ("\r", "\n"):
                    line = "".join(_WIN_BUF)
                    _WIN_BUF.clear()
                    print()
                    return line
                if ch == "\x08":
                    if _WIN_BUF:
                        _WIN_BUF.pop()
                else:
                    _WIN_BUF.append(ch)
            return None
        import select
        if select.select([sys.stdin], [], [], 0)[0]:
            ln = sys.stdin.readline()
            return ln.rstrip("\n") if ln else None
    except Exception:
        pass
    return None


def manual_pause():
    INTERRUPT["busy"] = True
    try:
        print("\n⏸ 已暂停：脚本现在不会再动浏览器。请在浏览器里手动补充 / 修改（可以切换页面，但请不要关掉整个浏览器窗口）。")
        print("   补充完后：直接回车 = 重新检查并继续当前这一步（已经做对的不会重复改）")
        print("            输入 skip 回车 = 当前这一步按人工处理完，直接进入下一步")
        print("            输入 q 回车 = 终止本次运行")
        flush_stdin()
        a = input("   > ").strip().lower()
    finally:
        INTERRUPT["busy"] = False
    if a in ("q", "quit", "退出"):
        raise SystemExit("用户终止")
    if a in ("skip", "s", "跳过", "next"):
        raise ResumeStep("skip")
    raise ResumeStep("redo")


def check_interrupt():
    """脚本运行中，随时在终端输入 p（或 pause / 暂停 / cmd+s）再回车，会在下一个安全点暂停"""
    if not INTERRUPT["on"] or INTERRUPT["busy"]:
        return
    now = time.time()
    if now - INTERRUPT["t"] < 0.4:
        return
    INTERRUPT["t"] = now
    line = _poll_line()
    if line is None:
        return
    cmd = re.sub(r"\s+", "", line.strip().lower())
    if cmd in PAUSE_CMDS:
        manual_pause()
    elif cmd:
        print(f"（收到「{line.strip()}」：不是暂停指令；要暂停请输入 p 再回车）")


def flush_stdin():
    try:
        import termios
        termios.tcflush(sys.stdin.fileno(), termios.TCIFLUSH)
    except Exception:
        pass


AUTO_RUN = True      # 一次跑完所有步骤：除了 manual=True 的确认（付款方式保存）外，其余确认自动继续


def ask(msg, manual=False):
    if AUTO_RUN and not manual:
        print(f"  [自动继续] {msg} → y")
        return True
    flush_stdin()
    while True:
        a = input(f"{msg} (y/n) ").strip().lower()
        if a in ("y", "yes", "是", "确认"):
            return True
        if a in ("n", "no", "否", "取消"):
            return False
        print(f"  收到「{a or '（空行）'}」，不是 y 或 n；请输入 y 继续或 n 取消。")


def note(msg):
    STATE["notes"] = STATE.get("notes", 0) + 1
    MANUAL.append(f"{STATE.get('step', '')}：{msg}")
    print(f"  ⚠ {msg}")


def pause(msg, dump=True):
    MANUAL.append(f"{STATE.get('step', '')}：{msg}")
    if dump and STATE["page"] is not None:
        dump_page(STATE["page"])
    input(f"\n>>> {msg}\n    完成后按 Enter 继续...")


def visible(loc, limit=40):
    out = []
    try:
        for i in range(min(loc.count(), limit)):
            item = loc.nth(i)
            if item.is_visible():
                out.append(item)
    except Exception:
        pass
    return out


def roots(target):
    return list(target.frames) if hasattr(target, "frames") else [target]


def first_visible(target, makers):
    for make in makers:
        for root in roots(target):
            try:
                found = visible(make(root))
            except Exception:
                found = []
            if found:
                return found[0]
    return None


def css(target, selector):
    return first_visible(target, [lambda r: r.locator(selector)])


def highlight(el):
    check_interrupt()
    try:
        el.scroll_into_view_if_needed()
        el.evaluate("e => { e.style.outline = '3px solid red'; e.style.outlineOffset = '2px'; }")
    except Exception:
        pass


def has_text(page, pattern):
    r = re.compile(pattern, re.I)
    return first_visible(page, [lambda root: root.get_by_text(r)]) is not None


def field(target, labels):
    makers = []
    for lab in labels:
        r = re.compile(lab, re.I)
        makers += [lambda x, r=r: x.get_by_label(r),
                   lambda x, r=r: x.get_by_role("textbox", name=r),
                   lambda x, r=r: x.get_by_placeholder(r)]
    return first_visible(target, makers)


def table_field(page, label_text):
    """旧式表格：左列标签文字，右列输入框（Property name / Address / City / Hotel name）"""
    xp = (f"xpath=//tr[td[normalize-space(.)='{label_text}'] or th[normalize-space(.)='{label_text}'] "
          f"or .//*[normalize-space(text())='{label_text}']]//input[not(@type='checkbox') and not(@type='hidden')]")
    return first_visible(page, [lambda r: r.locator(xp)])


def checkbox(target, labels):
    makers = []
    for lab in labels:
        r = re.compile(lab, re.I)
        makers += [lambda x, r=r: x.get_by_role("checkbox", name=r), lambda x, r=r: x.get_by_label(r)]
    return first_visible(target, makers)


def strip_ses(u):
    return re.sub(r"([?&])ses=[^&#]*", r"\1ses=_", u or "")


DUMP_JS = r"""
() => {
  const out = [];
  const sel = 'a,button,input,select,textarea,label,[role=button],[role=checkbox],[role=dialog],h1,h2,h3,h4,th,td';
  const mask = s => s.replace(/\S+@\S+/g, '<email>').replace(/(\+?86[\s-]?)?1[3-9]\d{9}/g, '<phone>');
  document.querySelectorAll(sel).forEach(e => {
    if (out.length > 500) return;
    const r = e.getBoundingClientRect();
    if (!r.width && !r.height) return;
    const tag = e.tagName.toLowerCase();
    const o = { tag, x: Math.round(r.x), y: Math.round(r.y) };
    for (const a of ['type','name','id','role','aria-label','placeholder','for','class']) {
      const v = e.getAttribute(a); if (v) o[a] = mask(v).slice(0, 80);
    }
    if (tag === 'select') o.options = [...e.options].map(x => x.text.trim()).slice(0, 40);
    if (tag === 'input' && ['checkbox','radio','submit','button'].includes(e.type)) o.value = (e.getAttribute('value') || '').slice(0, 60);
    if (!['input','textarea','select'].includes(tag)) {
      const t = (e.innerText || '').trim().replace(/\s+/g, ' ').slice(0, 80);
      if (t) o.text = mask(t);
    }
    out.push(o);
  });
  return out;
}
"""


def dump_page(page):
    try:
        data = {"step": STATE["step"], "url": strip_ses(page.url), "frames": []}
        for fr in page.frames:
            try:
                data["frames"].append({"name": fr.name, "url": strip_ses(fr.url), "elements": fr.evaluate(DUMP_JS)})
            except Exception:
                pass
        safe = re.sub(r"[^0-9A-Za-z]+", "_", STATE["step"]).strip("_") or "page"
        path = DEBUG_DIR / f"huazhu_debug_{BK}_{safe}.json"
        path.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
        if str(path) not in DEBUG_FILES:
            DEBUG_FILES.append(str(path))
        print(f"  （已导出页面结构：{path.name}，请发给维护者）")
    except Exception:
        pass


_DLG_PAGES = []


def arm_dialog(page):
    if any(p_ is page for p_ in _DLG_PAGES):
        return
    _DLG_PAGES.append(page)

    def _h(d):
        try:
            print(f"  浏览器弹窗（{d.type}）：{(d.message or '').strip()[:300]}")
            d.accept()
        except Exception:
            pass
    page.on("dialog", _h)


def fill_verified(el, val):
    """填写并读回；不一致时改用 全选+逐键输入。返回是否一致"""
    check_interrupt()
    try:
        el.scroll_into_view_if_needed(timeout=3000)
        el.fill(val)
        if el.input_value().strip() == val:
            return True
        el.click()
        el.press("Meta+A" if sys.platform == "darwin" else "Control+A")
        el.press("Delete")
        el.type(val, delay=40)
        el.press("Tab", timeout=2000)
        return el.input_value().strip() == val
    except Exception:
        return False


def set_checkbox(cb, on=True):
    """勾选/取消勾选；普通方式失败时改点所在的 label，再不行用脚本点击"""
    def st():
        try:
            return cb.is_checked()
        except Exception:
            return (cb.get_attribute("aria-checked") or "").lower() == "true"
    try:
        cb.check(timeout=3000) if on else cb.uncheck(timeout=3000)
        return True
    except Exception:
        pass
    try:
        if st() != on:
            lab = cb.locator("xpath=ancestor::label[1]")
            if lab.count():
                lab.first.click(timeout=3000)
            else:
                cb.evaluate("e => e.click()")
        return st() == on
    except Exception:
        return False



def scroll_step(page, dy=600):
    """向下（dy>0）或向上（dy<0）滚一屏：鼠标滚轮 + 页面里所有可滚动容器（含弹窗内部）"""
    try:
        vs = page.viewport_size or {"width": 1200, "height": 800}
        page.mouse.move(vs["width"] / 2, vs["height"] / 2)
        page.mouse.wheel(0, dy)
    except Exception:
        pass
    for r_ in roots(page):
        try:
            r_.evaluate("""(dy) => {
              const els = [document.scrollingElement || document.documentElement, ...document.querySelectorAll('*')];
              for (const e of els) {
                if (e.scrollHeight > e.clientHeight + 20) {
                  const oy = getComputedStyle(e).overflowY;
                  if (e === document.scrollingElement || e === document.documentElement || oy === 'auto' || oy === 'scroll') e.scrollBy(0, dy);
                }
              }
            }""", dy)
        except Exception:
            pass


def find_scrolling(page, makers, rounds=14):
    """找按钮：先在当前页面找；找不到就向下滚动继续找（最多 rounds 屏），仍没有再向上找。找不到返回 None"""
    btn = first_visible(page, makers)
    if btn is not None:
        return btn
    print("  当前视野里没找到按钮，向下滚动页面继续找 …")
    for _ in range(rounds):
        scroll_step(page, 600)
        page.wait_for_timeout(350)
        btn = first_visible(page, makers)
        if btn is not None:
            return btn
    print("  向下没找到，改为向上找 …")
    for _ in range(rounds):
        scroll_step(page, -700)
        page.wait_for_timeout(250)
        btn = first_visible(page, makers)
        if btn is not None:
            return btn
    return None


def save_makers():
    return [
        lambda r: r.get_by_role("button", name=re.compile(r"^\s*(Save|Save changes|Save and continue|Update|Confirm|Submit|Done)\b", re.I)),
        lambda r: r.locator("input[type=submit], input[type=button][value*=Save i], button[type=submit]"),
        lambda r: r.get_by_role("link", name=re.compile(r"^\s*(Save|Save changes|Save and continue|Update)\s*$", re.I)),
        lambda r: r.locator("[data-test-id*=save i], [data-testid*=save i], a[class*=save i], button[class*=save i]"),
        lambda r: r.locator("xpath=//*[self::button or self::a or self::input or @role='button'][normalize-space(.)='Save' or @value='Save']"),
        lambda r: r.get_by_text(re.compile(r"^\s*Save\s*$")),
        lambda r: r.get_by_role("button", name=re.compile(r"^\s*Continue\s*$", re.I)),
    ]


def save(page, what, near=None, confirm=False):
    check_interrupt()
    if DRY_RUN:
        print(f"[仅检查] 不保存：{what}")
        return "已检查"
    print(f"将保存：{what}")
    if confirm and not ask("确认保存?", manual=True):
        return "已跳过"
    btn = None
    if near is not None:      # 优先点输入框所在表单里的保存按钮
        try:
            form = near.locator("xpath=ancestor::form[1]")
            if form.count():
                for cand in form.locator("input[type=submit], button, input[type=button], a[role=button]").all():
                    try:
                        lab = (cand.inner_text() or cand.get_attribute("value") or "").strip()
                        if cand.is_visible() and re.match(r"^(Save|Save changes|Update|Submit|Confirm|Done)\b", lab, re.I) \
                                and not re.search(r"back|delete", lab, re.I):
                            btn = cand
                            break
                    except Exception:
                        continue
        except Exception:
            btn = None
    btn = btn or find_scrolling(page, save_makers())
    if btn is None:
        pause("未找到保存按钮，请在浏览器中手动点击 Save")
        return "手动处理"
    highlight(btn)
    try:
        print("  点击保存按钮：" + ((btn.inner_text() or btn.get_attribute("value") or "").strip()[:40] or "（无文字）"))
    except Exception:
        pass
    arm_dialog(page)
    btn.click()
    try:
        page.wait_for_load_state("domcontentloaded", timeout=15000)
    except Exception:
        pass
    page.wait_for_timeout(2500)
    msgs = []
    for r_ in roots(page):
        try:
            msgs += r_.evaluate("() => [...document.querySelectorAll('[role=alert],[class*=error i],[class*=alert i],[class*=invalid i],[class*=warning i],[class*=success i]')]"
                                ".filter(e => e.offsetParent && e.innerText.trim()).map(e => e.innerText.trim().replace(/\\s+/g, ' ').slice(0, 160)).slice(0, 3)")
        except Exception:
            pass
    for m_ in list(dict.fromkeys(msgs))[:4]:
        print(f"  保存后页面提示：{m_}")
    return "已完成"


def run(name, fn):
    STATE["idx"] = STATE.get("idx", 0) + 1
    tot = STATE.get("total")
    print(f"\n========== {('[%d/%d] ' % (STATE['idx'], tot)) if tot else ''}{name} ==========")
    STATE["step"] = name
    n0 = STATE.get("notes", 0)
    check_interrupt_safe = True
    redo = 0
    while True:
        try:
            check_interrupt()
            SUMMARY[name] = fn() or "已完成"
            break
        except ResumeStep as r_:
            if r_.args and r_.args[0] == "skip":
                SUMMARY[name] = "已完成（人工补充，已跳过自动处理）"
                print("  → 这一步按人工处理完成，继续下一步")
                break
            redo += 1
            if redo > 4:
                SUMMARY[name] = "手动处理"
                break
            if RECOVER["fn"]:
                try:
                    RECOVER["fn"]()
                except Exception:
                    pass
            print(f"  ↻ 重新检查并继续这一步（第 {redo} 次）…")
            continue
        except Exception as e:
            first = (str(e).strip().splitlines() or [""])[0][:200]
            print(f"执行异常（{type(e).__name__}）：{first}")
            pause(f"{name}：请在浏览器中手动完成这一步")
            SUMMARY[name] = "手动处理"
            break
    # 有问题就停下来：这一步出现过 ⚠ 警告，或结果是手动处理/没做成，先让你看，再决定继续还是终止
    bad = STATE.get("notes", 0) > n0 or re.search(r"失败|未成功|停止|已跳过|未 approve|未提交", str(SUMMARY.get(name, "")))
    if AUTO_RUN and bad and not DRY_RUN:
        flush_stdin()
        print(f"\n!!! 第「{name}」步有需要关注的情况：{SUMMARY.get(name)}")
        for m_ in MANUAL[-(STATE.get('notes', 0) - n0):] if STATE.get("notes", 0) > n0 else []:
            print(f"    · {m_[:200]}")
        a = input("    处理好后按 Enter 继续下一步；输入 q 终止本次运行：").strip().lower()
        if a == "q":
            raise SystemExit("用户终止（已停在有问题的步骤）")


# ================= 网址直达 / 进入后台 =================
def page_url(key, **extra):
    path, params, _ = PAGES[key]
    q = {"hotel_id": BK, "lang": "en", **params, **extra}
    if STATE["ses"]:
        q["ses"] = STATE["ses"]
    return ADMIN + path + "?" + urlencode(q)


def open_page(page, key):
    page.goto(page_url(key))
    page.wait_for_load_state("domcontentloaded")
    page.wait_for_timeout(1500)
    STATE["page"] = page
    if not has_text(page, PAGES[key][2]):
        pause(f"页面没有显示预期内容（{key}）。如被要求重新登录，请完成后按 Enter")
        page.goto(page_url(key))
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(1500)
    return page


def _is_backend_url(u):
    try:
        host = (urlparse(u).hostname or "").lower()
    except Exception:
        return False
    if not host.endswith(".booking.com") or host.startswith(("cs.", "www.")):
        return False
    return any(x in host for x in ("admin", "hoffice", "extranet")) or bool(re.search(r"[?&]ses=", u or ""))


def _ses_of(u):
    m = re.search(r"[?&]ses=([^&#]+)", u, re.I)
    return m.group(1) if m else ""


def find_backend_page(context, loose=False):
    bk_rx = re.compile(rf"(?<!\d){BK}(?!\d)")
    loose_hit = None
    for pg in context.pages:
        try:
            urls = [pg.url] + [f.url for f in pg.frames]
        except Exception:
            continue
        for u in urls:
            if not _is_backend_url(u):
                continue
            dec = unquote(unquote(u))
            if bk_rx.search(dec):
                return pg, _ses_of(u)
            other = re.search(r"hotel_id=(\d+)", dec)
            if loose and not (other and other.group(1) != BK):
                loose_hit = (pg, _ses_of(u))
    return loose_hit if loose_hit else (None, "")


def _open_tabs_summary(context):
    out = []
    for pg in context.pages:
        try:
            p = urlparse(pg.url)
            out.append(f"{p.hostname or p.scheme}{p.path[:60]}")
        except Exception:
            pass
    return out


def click_el(page, el, wait=1000):
    highlight(el)
    page.wait_for_timeout(250)
    el.click()
    page.wait_for_timeout(wait)


def click_maybe_popup(context, page, el, wait=2500):
    highlight(el)
    before = len(context.pages)
    el.click()
    page.wait_for_timeout(wait)
    if len(context.pages) > before:
        new = context.pages[-1]
        new.wait_for_load_state("domcontentloaded")
        new.bring_to_front()
        STATE["page"] = new
        return new
    page.wait_for_load_state("domcontentloaded")
    return page


def _stuck_login_pages(context):
    out = []
    for pg in context.pages:
        try:
            if "okta.com" in (urlparse(pg.url).hostname or ""):
                out.append(pg)
        except Exception:
            pass
    return out


def _page_mentions_bk(pg):
    """后台页面网址里没有 hotel_id 时，看页面标题/正文里有没有这家的 BK ID"""
    try:
        txt = pg.evaluate("() => (document.title || '') + ' ' + (document.body ? document.body.innerText.slice(0, 4000) : '')")
        return bool(re.search(rf"(?<!\d){BK}(?!\d)", txt or ""))
    except Exception:
        return False


def _backend_candidates(context):
    """所有「看起来是后台」的标签页（admin / hoffice / extranet），并带上网址里的 hotel_id（如果有）"""
    out = []
    for pg in context.pages:
        try:
            urls = [pg.url] + [f.url for f in pg.frames]
        except Exception:
            continue
        for u in urls:
            if _is_backend_url(u):
                other = re.search(r"hotel_id=(\d+)", unquote(unquote(u)))
                out.append((pg, u, other.group(1) if other else None))
                break
    return out


def enter_backend(context, page):
    """打开 cs.booking.com 酒店详情页 → 点蓝色 (BK ID) 进入后台。
    v3.34 自动识别：① 网址里有这家 BK ID → 直接认；② 后台页面网址没带 hotel_id 时，页面里出现这家 BK ID 也认；
    ③ 只有一个后台页面、且没有指向别家酒店，稳定 4 秒后自动认（不用再按 Enter / 粘贴链接）；
    ④ 随时在终端粘贴后台网址再回车，脚本会在自己的浏览器里打开它；回车一次 = 立即宽松识别。"""
    pre, pre_ses = find_backend_page(context, loose=True)       # 你已经在后台页面里了：直接用，不再等待
    if pre is not None:
        STATE["ses"] = pre_ses
        pre.bring_to_front()
        STATE["page"] = pre
        print(f"检测到已经在后台页面：直接使用当前页面继续（{BK}）")
        return pre
    page.goto(CS_DETAILS)
    print("如需登录 / MFA，请在浏览器中完成；进入后台后脚本会自动识别并继续，不需要按回车或粘贴链接。")
    link_rx = re.compile(rf"^\s*\(?\s*{BK}\s*\)?\s*$")
    t0 = time.time()
    deadline = t0 + 900
    clicked = hinted = reloaded = direct = False
    clicks, last_click = 0, 0.0
    last_tabs, last_diag = None, 0
    cand_key, cand_since = None, 0.0
    while time.time() < deadline:
        line = _poll_line()
        confirmed = line is not None
        if line and line.strip().startswith("http") and "booking.com" in line:
            np_ = context.new_page()
            try:
                print("  在脚本的浏览器里打开你粘贴的网址…")
                np_.goto(line.strip())
                np_.wait_for_timeout(3000)
            except Exception as e:
                print(f"  打开失败：{type(e).__name__}")
        pg, ses = find_backend_page(context, loose=confirmed)
        if pg is None:
            cands = [(p_, u_, h_) for p_, u_, h_ in _backend_candidates(context) if h_ in (None, BK)]
            for p_, u_, h_ in cands:      # ② 页面里出现 BK ID
                if _page_mentions_bk(p_):
                    pg, ses = p_, _ses_of(u_)
                    break
            if pg is None and cands:       # ③ 有后台页面（没带别家 hotel_id）：稳定 1.5 秒后认；多个时取最后打开的
                key = cands[-1][1]
                if key != cand_key:
                    cand_key, cand_since = key, time.time()
                elif time.time() - cand_since >= 1.5:
                    pg, ses = cands[-1][0], _ses_of(cands[-1][1])
            elif not cands:
                cand_key = None
        if pg is not None:
            STATE["ses"] = ses
            pg.bring_to_front()
            STATE["page"] = pg
            print(f"已进入后台：{CONFIG['hotel_name']}（{BK}）")
            return pg
        if confirmed:
            cur_ = [p_ for p_ in context.pages if not p_.is_closed() and (urlparse(p_.url).hostname or "").endswith(".booking.com")
                    and not (urlparse(p_.url).hostname or "").startswith(("cs.", "www."))]
            if cur_:                    # 按回车 = 就用当前这个页面，不再等识别
                pg = cur_[-1]
                STATE["ses"] = _ses_of(pg.url)
                pg.bring_to_front()
                STATE["page"] = pg
                print("按你的指示：直接使用当前页面继续")
                return pg
            for sp in _stuck_login_pages(context):
                try:
                    print("  刷新停在 okta 的标签页…")
                    sp.reload()
                    sp.wait_for_timeout(4000)
                except Exception:
                    pass
            continue
        if not clicked or (clicks < 5 and time.time() - last_click > 12):
            # 蓝色 (BK ID) 链接可能在别的窗口 / 弹窗 / 第二个标签页里：把所有非后台页面都找一遍（含各自的 iframe）
            link, src = None, None
            for pg_ in [page] + [p_ for p_ in context.pages if p_ is not page]:
                try:
                    if pg_.is_closed() or _is_backend_url(pg_.url) or "okta.com" in (urlparse(pg_.url).hostname or ""):
                        continue
                    link = first_visible(pg_, [
                        lambda r: r.locator(f"a[href*='admin.booking.com'][href*='{BK}']"),
                        lambda r: r.get_by_role("link", name=link_rx),
                        lambda r: r.locator("a").filter(has_text=link_rx),
                        lambda r: r.locator(f"a:has-text('{BK}')")])
                except Exception:
                    link = None
                if link is not None:
                    src = pg_
                    break
            if link is not None:
                where = "当前窗口" if src is page else "另一个窗口/弹窗"
                print(f"  找到后台入口链接（在{where}），点击… 第 {clicks + 1} 次")
                try:
                    click_maybe_popup(context, src, link, wait=3000)
                except Exception as e:
                    print(f"  点击没成功（{type(e).__name__}），稍后重试")
                clicked = True
                clicks += 1
                last_click = time.time()
                continue
        el = time.time() - t0
        if not reloaded and el > 45 and not _stuck_login_pages(context):
            print("（45 秒还没进入后台：自动刷新 cs 页面一次）")
            try:
                page.goto(CS_DETAILS)
            except Exception:
                pass
            reloaded = True
        if not direct and el > 90:
            print("（90 秒还没进入后台：尝试直接打开 General info 网址一次）")
            try:
                dp = context.new_page()
                dp.goto(page_url("general_info"))
            except Exception:
                pass
            direct = True
        if not hinted and el > 10:
            print(f"请在【脚本打开的浏览器】中点击酒店名下方的蓝色数字 ({BK}) 进入后台；进入后脚本会自动识别。如果你已经在后台页面里：直接在这里按回车，脚本就用当前页面继续。")
            print("如果你是在别的浏览器里进入的后台：把后台网址（admin.booking.com 开头）粘贴到这个终端再回车，脚本会在自己的浏览器里打开它。")
            hinted = True
        if hinted and time.time() - last_diag > 20:
            tabs = _open_tabs_summary(context)
            if tabs != last_tabs:
                print("（脚本当前看到的标签页：" + "；".join(tabs) + "）")
                last_tabs = tabs
            last_diag = time.time()
        time.sleep(1.2)
    raise RuntimeError("未能进入后台")


def _profile_in_use(d):
    lock = d / "SingletonLock"
    try:
        if not (lock.is_symlink() or lock.exists()):
            return False
        pid = int(os.readlink(lock).rsplit("-", 1)[1])
        os.kill(pid, 0)
        return True
    except PermissionError:
        return True
    except (ValueError, IndexError, OSError):
        return False


def pick_profile():
    base = PROFILE_BASE
    for i in range(1, 9):
        d = base if i == 1 else Path(str(base) + f"_{i}")
        if not d.exists():
            if i > 1 and base.exists():
                print(f"为这个终端窗口新建独立的浏览器配置（{d.name}），从主配置复制登录状态…")
                try:
                    shutil.copytree(base, d, dirs_exist_ok=True, ignore_dangling_symlinks=True,
                                    ignore=shutil.ignore_patterns("Singleton*", "Crashpad", "*.lock", "Cache", "Code Cache", "GPUCache", "Service Worker"))
                except Exception as e:
                    print(f"  （复制登录状态没有完全成功：{type(e).__name__}；如需要请在新窗口里重新登录）")
            return d
        if not _profile_in_use(d):
            return d
    return base


def launch_browser(p):
    global PROFILE_DIR
    PROFILE_DIR = pick_profile()
    print(f"本窗口使用浏览器配置：{PROFILE_DIR.name}")
    for _ in range(3):
        try:
            return p.chromium.launch_persistent_context(str(PROFILE_DIR), headless=False)
        except Exception as e:
            if not re.search(r"existing browser session|already in use|ProcessSingleton|SingletonLock", str(e), re.I):
                raise
            print("\n上次运行打开的测试浏览器还没有完全关闭，浏览器配置被占用。")
            if ask("自动关闭它并清理后重试？（不影响你平时用的 Chrome）", manual=True):
                if sys.platform != "win32":
                    subprocess.run(["pkill", "-f", str(PROFILE_DIR)], capture_output=True)
                for nm in ("SingletonLock", "SingletonSocket", "SingletonCookie"):
                    try:
                        (PROFILE_DIR / nm).unlink()
                    except OSError:
                        pass
                time.sleep(2)
            else:
                input("请手动退出所有「Google Chrome for Testing」窗口，然后按 Enter 重试...")
    return p.chromium.launch_persistent_context(str(PROFILE_DIR), headless=False)


def css_first(target, selector):
    return first_visible(target, [lambda r: r.locator(selector)])


# ================= 中国邮编表（用户提供，v1.2 内置） =================
POSTAL_JSON = r'''{"province_default":{"北京市":"100000","天津市":"300000","上海市":"200000","重庆市":"400000","河北省":"050000","山西省":"030000","内蒙古自治区":"010000","辽宁省":"110000","吉林省":"130000","黑龙江省":"150000","江苏省":"210000","浙江省":"310000","安徽省":"230000","福建省":"350000","江西省":"330000","山东省":"250000","河南省":"450000","湖北省":"430000","湖南省":"410000","广东省":"510000","广西壮族自治区":"530000","海南省":"570000","四川省":"610000","贵州省":"550000","云南省":"650000","西藏自治区":"850000","陕西省":"710000","甘肃省":"730000","青海省":"810000","宁夏回族自治区":"750000","新疆维吾尔自治区":"830000","香港特别行政区":"999077","澳门特别行政区":"999078","台湾省":"100"},"cities":[["北京市","北京市","100000"],["天津市","天津市","300000"],["上海市","上海市","200000"],["重庆市","重庆市","400000"],["河北省","石家庄市","050000"],["河北省","唐山市","063000"],["河北省","秦皇岛市","066000"],["河北省","邯郸市","056000"],["河北省","邢台市","054000"],["河北省","保定市","071000"],["河北省","张家口市","075000"],["河北省","承德市","067000"],["河北省","沧州市","061000"],["河北省","廊坊市","065000"],["河北省","衡水市","053000"],["山西省","太原市","030000"],["山西省","大同市","037000"],["山西省","阳泉市","045000"],["山西省","长治市","046000"],["山西省","晋城市","048000"],["山西省","朔州市","036000"],["山西省","晋中市","030600"],["山西省","运城市","044000"],["山西省","忻州市","034000"],["山西省","临汾市","041000"],["山西省","吕梁市","033000"],["内蒙古自治区","呼和浩特市","010000"],["内蒙古自治区","包头市","014000"],["内蒙古自治区","乌海市","016000"],["内蒙古自治区","赤峰市","024000"],["内蒙古自治区","通辽市","028000"],["内蒙古自治区","鄂尔多斯市","017000"],["内蒙古自治区","呼伦贝尔市","021000"],["内蒙古自治区","巴彦淖尔市","015000"],["内蒙古自治区","乌兰察布市","012000"],["内蒙古自治区","兴安盟","137400"],["内蒙古自治区","锡林郭勒盟","026000"],["内蒙古自治区","阿拉善盟","750300"],["辽宁省","沈阳市","110000"],["辽宁省","大连市","116000"],["辽宁省","鞍山市","114000"],["辽宁省","抚顺市","113000"],["辽宁省","本溪市","117000"],["辽宁省","丹东市","118000"],["辽宁省","锦州市","121000"],["辽宁省","营口市","115000"],["辽宁省","阜新市","123000"],["辽宁省","辽阳市","111000"],["辽宁省","盘锦市","124000"],["辽宁省","铁岭市","112000"],["辽宁省","朝阳市","122000"],["辽宁省","葫芦岛市","125000"],["吉林省","长春市","130000"],["吉林省","吉林市","132000"],["吉林省","四平市","136000"],["吉林省","辽源市","136200"],["吉林省","通化市","134000"],["吉林省","白山市","134300"],["吉林省","松原市","138000"],["吉林省","白城市","137000"],["吉林省","延边朝鲜族自治州","133000"],["黑龙江省","哈尔滨市","150000"],["黑龙江省","齐齐哈尔市","161000"],["黑龙江省","鸡西市","158100"],["黑龙江省","鹤岗市","154100"],["黑龙江省","双鸭山市","155100"],["黑龙江省","大庆市","163000"],["黑龙江省","伊春市","153000"],["黑龙江省","佳木斯市","154000"],["黑龙江省","七台河市","154600"],["黑龙江省","牡丹江市","157000"],["黑龙江省","黑河市","164300"],["黑龙江省","绥化市","152000"],["黑龙江省","大兴安岭地区","165000"],["江苏省","南京市","210000"],["江苏省","无锡市","214000"],["江苏省","徐州市","221000"],["江苏省","常州市","213000"],["江苏省","苏州市","215000"],["江苏省","南通市","226000"],["江苏省","连云港市","222000"],["江苏省","淮安市","223001"],["江苏省","盐城市","224000"],["江苏省","扬州市","225000"],["江苏省","镇江市","212000"],["江苏省","泰州市","225300"],["江苏省","宿迁市","223800"],["浙江省","杭州市","310000"],["浙江省","宁波市","315000"],["浙江省","温州市","325000"],["浙江省","嘉兴市","314000"],["浙江省","湖州市","313000"],["浙江省","绍兴市","312000"],["浙江省","金华市","321000"],["浙江省","衢州市","324000"],["浙江省","舟山市","316000"],["浙江省","台州市","318000"],["浙江省","丽水市","323000"],["安徽省","合肥市","230000"],["安徽省","芜湖市","241000"],["安徽省","蚌埠市","233000"],["安徽省","淮南市","232000"],["安徽省","马鞍山市","243000"],["安徽省","淮北市","235000"],["安徽省","铜陵市","244000"],["安徽省","安庆市","246000"],["安徽省","黄山市","245000"],["安徽省","滁州市","239000"],["安徽省","阜阳市","236000"],["安徽省","宿州市","234000"],["安徽省","六安市","237000"],["安徽省","亳州市","236800"],["安徽省","池州市","247000"],["安徽省","宣城市","242000"],["福建省","福州市","350000"],["福建省","厦门市","361000"],["福建省","莆田市","351100"],["福建省","三明市","365000"],["福建省","泉州市","362000"],["福建省","漳州市","363000"],["福建省","南平市","353000"],["福建省","龙岩市","364000"],["福建省","宁德市","352100"],["江西省","南昌市","330000"],["江西省","景德镇市","333000"],["江西省","萍乡市","337000"],["江西省","九江市","332000"],["江西省","新余市","338000"],["江西省","鹰潭市","335000"],["江西省","赣州市","341000"],["江西省","吉安市","343000"],["江西省","宜春市","336000"],["江西省","抚州市","344000"],["江西省","上饶市","334000"],["山东省","济南市","250000"],["山东省","青岛市","266000"],["山东省","淄博市","255000"],["山东省","枣庄市","277100"],["山东省","东营市","257000"],["山东省","烟台市","264000"],["山东省","潍坊市","261000"],["山东省","济宁市","272000"],["山东省","泰安市","271000"],["山东省","威海市","264200"],["山东省","日照市","276800"],["山东省","临沂市","276000"],["山东省","德州市","253000"],["山东省","聊城市","252000"],["山东省","滨州市","256600"],["山东省","菏泽市","274000"],["河南省","郑州市","450000"],["河南省","开封市","475000"],["河南省","洛阳市","471000"],["河南省","平顶山市","467000"],["河南省","安阳市","455000"],["河南省","鹤壁市","458000"],["河南省","新乡市","453000"],["河南省","焦作市","454150"],["河南省","濮阳市","457000"],["河南省","许昌市","461000"],["河南省","漯河市","462000"],["河南省","三门峡市","472000"],["河南省","南阳市","473000"],["河南省","商丘市","476000"],["河南省","信阳市","464000"],["河南省","周口市","466000"],["河南省","驻马店市","463000"],["河南省","济源市","459000"],["湖北省","武汉市","430000"],["湖北省","黄石市","435000"],["湖北省","十堰市","442000"],["湖北省","宜昌市","443000"],["湖北省","襄阳市","441000"],["湖北省","鄂州市","436000"],["湖北省","荆门市","448000"],["湖北省","孝感市","432000"],["湖北省","荆州市","434000"],["湖北省","黄冈市","438000"],["湖北省","咸宁市","437000"],["湖北省","随州市","441300"],["湖北省","恩施土家族苗族自治州","445000"],["湖北省","仙桃市","433000"],["湖北省","潜江市","433100"],["湖北省","天门市","431700"],["湖北省","神农架林区","442400"],["湖南省","长沙市","410000"],["湖南省","株洲市","412000"],["湖南省","湘潭市","411100"],["湖南省","衡阳市","421000"],["湖南省","邵阳市","422000"],["湖南省","岳阳市","414000"],["湖南省","常德市","415000"],["湖南省","张家界市","427000"],["湖南省","益阳市","413000"],["湖南省","郴州市","423000"],["湖南省","永州市","425000"],["湖南省","怀化市","418000"],["湖南省","娄底市","417000"],["湖南省","湘西土家族苗族自治州","416000"],["广东省","广州市","510000"],["广东省","韶关市","512000"],["广东省","深圳市","518000"],["广东省","珠海市","519000"],["广东省","汕头市","515000"],["广东省","佛山市","528000"],["广东省","江门市","529000"],["广东省","湛江市","524000"],["广东省","茂名市","525000"],["广东省","肇庆市","526000"],["广东省","惠州市","516000"],["广东省","梅州市","514000"],["广东省","汕尾市","516600"],["广东省","河源市","517000"],["广东省","阳江市","529500"],["广东省","清远市","511500"],["广东省","东莞市","523000"],["广东省","中山市","528400"],["广东省","潮州市","521000"],["广东省","揭阳市","522000"],["广东省","云浮市","527300"],["广西壮族自治区","南宁市","530000"],["广西壮族自治区","柳州市","545000"],["广西壮族自治区","桂林市","541000"],["广西壮族自治区","梧州市","543000"],["广西壮族自治区","北海市","536000"],["广西壮族自治区","防城港市","538000"],["广西壮族自治区","钦州市","535000"],["广西壮族自治区","贵港市","537100"],["广西壮族自治区","玉林市","537000"],["广西壮族自治区","百色市","533000"],["广西壮族自治区","贺州市","542800"],["广西壮族自治区","河池市","547000"],["广西壮族自治区","来宾市","546100"],["广西壮族自治区","崇左市","532200"],["海南省","海口市","570000"],["海南省","三亚市","572000"],["海南省","三沙市","573199"],["海南省","儋州市","571700"],["海南省","五指山市","572200"],["海南省","琼海市","571400"],["海南省","文昌市","571300"],["海南省","万宁市","571500"],["海南省","东方市","572600"],["海南省","定安县","571200"],["海南省","屯昌县","571600"],["海南省","澄迈县","571900"],["海南省","临高县","571800"],["海南省","白沙黎族自治县","572800"],["海南省","昌江黎族自治县","572700"],["海南省","乐东黎族自治县","572500"],["海南省","陵水黎族自治县","572400"],["海南省","保亭黎族苗族自治县","572300"],["海南省","琼中黎族苗族自治县","572900"],["四川省","成都市","610000"],["四川省","自贡市","643000"],["四川省","攀枝花市","617000"],["四川省","泸州市","646000"],["四川省","德阳市","618000"],["四川省","绵阳市","621000"],["四川省","广元市","628000"],["四川省","遂宁市","629000"],["四川省","内江市","641000"],["四川省","乐山市","614000"],["四川省","南充市","637000"],["四川省","眉山市","620010"],["四川省","宜宾市","644000"],["四川省","广安市","638000"],["四川省","达州市","635000"],["四川省","雅安市","625000"],["四川省","巴中市","636600"],["四川省","资阳市","641300"],["四川省","阿坝藏族羌族自治州","624000"],["四川省","甘孜藏族自治州","626000"],["四川省","凉山彝族自治州","615000"],["贵州省","贵阳市","550000"],["贵州省","六盘水市","553000"],["贵州省","遵义市","563000"],["贵州省","安顺市","561000"],["贵州省","毕节市","551700"],["贵州省","铜仁市","554300"],["贵州省","黔西南布依族苗族自治州","562400"],["贵州省","黔东南苗族侗族自治州","556000"],["贵州省","黔南布依族苗族自治州","558000"],["云南省","昆明市","650000"],["云南省","曲靖市","655000"],["云南省","玉溪市","653100"],["云南省","保山市","678000"],["云南省","昭通市","657000"],["云南省","丽江市","674100"],["云南省","普洱市","665000"],["云南省","临沧市","677000"],["云南省","楚雄彝族自治州","675000"],["云南省","红河哈尼族彝族自治州","661100"],["云南省","文山壮族苗族自治州","663000"],["云南省","西双版纳傣族自治州","666100"],["云南省","大理白族自治州","671000"],["云南省","德宏傣族景颇族自治州","678400"],["云南省","怒江傈僳族自治州","673100"],["云南省","迪庆藏族自治州","674400"],["西藏自治区","拉萨市","850000"],["西藏自治区","日喀则市","857000"],["西藏自治区","昌都市","854000"],["西藏自治区","林芝市","860000"],["西藏自治区","山南市","856000"],["西藏自治区","那曲市","852000"],["西藏自治区","阿里地区","859000"],["陕西省","西安市","710000"],["陕西省","铜川市","727000"],["陕西省","宝鸡市","721000"],["陕西省","咸阳市","712000"],["陕西省","渭南市","714000"],["陕西省","延安市","716000"],["陕西省","汉中市","723000"],["陕西省","榆林市","719000"],["陕西省","安康市","725000"],["陕西省","商洛市","726000"],["甘肃省","兰州市","730000"],["甘肃省","嘉峪关市","735100"],["甘肃省","金昌市","737100"],["甘肃省","白银市","730900"],["甘肃省","天水市","741000"],["甘肃省","武威市","733000"],["甘肃省","张掖市","734000"],["甘肃省","平凉市","744000"],["甘肃省","酒泉市","735000"],["甘肃省","庆阳市","745000"],["甘肃省","定西市","743000"],["甘肃省","陇南市","746000"],["甘肃省","临夏回族自治州","731100"],["甘肃省","甘南藏族自治州","747000"],["青海省","西宁市","810000"],["青海省","海东市","810600"],["青海省","海北藏族自治州","812200"],["青海省","黄南藏族自治州","811300"],["青海省","海南藏族自治州","813000"],["青海省","果洛藏族自治州","814000"],["青海省","玉树藏族自治州","815000"],["青海省","海西蒙古族藏族自治州","817000"],["宁夏回族自治区","银川市","750000"],["宁夏回族自治区","石嘴山市","753000"],["宁夏回族自治区","吴忠市","751100"],["宁夏回族自治区","固原市","756000"],["宁夏回族自治区","中卫市","755000"],["新疆维吾尔自治区","乌鲁木齐市","830000"],["新疆维吾尔自治区","克拉玛依市","834000"],["新疆维吾尔自治区","吐鲁番市","838000"],["新疆维吾尔自治区","哈密市","839000"],["新疆维吾尔自治区","昌吉回族自治州","831100"],["新疆维吾尔自治区","博尔塔拉蒙古自治州","833400"],["新疆维吾尔自治区","巴音郭楞蒙古自治州","841000"],["新疆维吾尔自治区","阿克苏地区","843000"],["新疆维吾尔自治区","克孜勒苏柯尔克孜自治州","845350"],["新疆维吾尔自治区","喀什地区","844000"],["新疆维吾尔自治区","和田地区","848000"],["新疆维吾尔自治区","伊犁哈萨克自治州","835000"],["新疆维吾尔自治区","塔城地区","834700"],["新疆维吾尔自治区","阿勒泰地区","836500"],["新疆维吾尔自治区","石河子市","832000"],["新疆维吾尔自治区","阿拉尔市","843300"],["新疆维吾尔自治区","图木舒克市","843900"],["新疆维吾尔自治区","五家渠市","831300"],["河北省","雄安新区","071700"],["浙江省","义乌市","322000"]],"county":{"北京市-东城区":"100010","北京市-西城区":"100032","北京市-朝阳区":"100020","北京市-丰台区":"100071","北京市-石景山区":"100043","北京市-海淀区":"100080","北京市-门头沟区":"102300","北京市-房山区":"102488","北京市-通州区":"101100","北京市-顺义区":"101300","北京市-昌平区":"102200","北京市-大兴区":"102600","北京市-怀柔区":"101400","北京市-平谷区":"101200","北京市-密云区":"101500","北京市-延庆区":"102100","天津市-和平区":"300041","天津市-河东区":"300171","天津市-河西区":"300202","天津市-南开区":"300100","天津市-河北区":"300143","天津市-红桥区":"300131","天津市-东丽区":"300300","天津市-西青区":"300380","天津市-津南区":"300350","天津市-北辰区":"300400","天津市-武清区":"301700","天津市-宝坻区":"301800","天津市-滨海新区":"300450","天津市-宁河区":"301500","天津市-静海区":"301600","天津市-蓟州区":"301900","上海市-黄浦区":"200001","上海市-徐汇区":"200030","上海市-长宁区":"200050","上海市-静安区":"200040","上海市-普陀区":"200333","上海市-虹口区":"200080","上海市-杨浦区":"200082","上海市-闵行区":"201100","上海市-宝山区":"201900","上海市-嘉定区":"201800","上海市-浦东新区":"200120","上海市-金山区":"200540","上海市-松江区":"201600","上海市-青浦区":"201700","上海市-奉贤区":"201400","上海市-崇明区":"202150","重庆市-渝中区":"400010","重庆市-江北区":"400020","重庆市-南岸区":"400060","重庆市-九龙坡区":"400050","重庆市-沙坪坝区":"400030","重庆市-大渡口区":"400080","重庆市-北碚区":"400700","重庆市-渝北区":"401120","重庆市-巴南区":"401320","重庆市-万州区":"404000","重庆市-涪陵区":"408000","重庆市-永川区":"402160"}}'''
_PD = json.loads(POSTAL_JSON)
PROVINCE_DEFAULT = _PD["province_default"]          # 省级默认邮编（兜底）
MUNICIPALITIES = ("北京市", "天津市", "上海市", "重庆市")
SYSTEM_PLACES = {"香港特别行政区": "999077", "澳门特别行政区": "999078", "台湾省": "999079"}   # 港澳台统一用系统码


def _build_postal_data():
    """把「省|市:邮编」「省-县区:邮编」整理成 {省: {cities | districts}}：直辖市到区，其他省到地级市"""
    data = {"全国": {}}
    d = data["全国"]
    for prov, city, code in _PD["cities"]:
        if prov in MUNICIPALITIES:
            d.setdefault(prov, {"general": code, "districts": {}})["general"] = code
        elif prov in SYSTEM_PLACES:
            d[prov] = {"general_system_code": SYSTEM_PLACES[prov]}
        else:
            d.setdefault(prov, {"cities": {}})["cities"][city] = code
    for key, code in _PD["county"].items():
        prov, county = key.split("-", 1)
        if prov in MUNICIPALITIES:
            d.setdefault(prov, {"general": PROVINCE_DEFAULT.get(prov, code), "districts": {}})["districts"][county] = code
    for prov, code in SYSTEM_PLACES.items():
        d[prov] = {"general_system_code": code}
    return data


POSTAL_DATA = _build_postal_data()


def _postal_index():
    muni, cities, sysc = {}, [], {}
    for region, provs in POSTAL_DATA.items():
        for prov, v in provs.items():
            if "districts" in v:
                muni[prov] = v
            elif "cities" in v:
                for c, code in v["cities"].items():
                    cities.append((prov, c, code))
            elif "general_system_code" in v:
                sysc[prov] = v["general_system_code"]
    return muni, cities, sysc


_POSTAL_IDX = None


def _prov_short(prov):
    return re.sub(r"(特别行政区|维吾尔自治区|壮族自治区|回族自治区|自治区|省|市)$", "", prov)


def lookup_postal(*texts):
    """按顺序在各段文字里找：港澳台→系统码；直辖市→区（匹配不到区用市通用码）；其他省→地级市；
    最后才用省级默认邮编兜底（会提醒核对）。返回 dict 或 None"""
    global _POSTAL_IDX
    if _POSTAL_IDX is None:
        _POSTAL_IDX = _postal_index()
    muni, cities, sysc = _POSTAL_IDX
    for raw in texts:
        t = re.sub(r"\s+", "", unicodedata.normalize("NFKC", str(raw or "")))
        if not t:
            continue
        for key, nm in (("香港", "香港特别行政区"), ("澳门", "澳门特别行政区"), ("台湾", "台湾省")):
            if key in t and nm in sysc:
                return {"code": sysc[nm], "place": nm, "level": "港澳台系统码", "source": t[:30]}
        hits = [(t.find(m[:-1]), m) for m in muni if m[:-1] in t]
        prov_hits = [p for p in {p for p, _, _ in cities} if p in t or (len(_prov_short(p)) >= 2 and _prov_short(p) in t)]
        cand = []
        for prov, c, code in cities:
            i = t.find(c)
            if i >= 0:
                cand.append((i, -len(c), prov, c, code))
        if cand and prov_hits:
            narrowed = [x for x in cand if x[2] in prov_hits]
            cand = narrowed or cand
        if hits and (not cand or min(hits)[0] <= min(cand)[0]):
            mname = min(hits)[1]
            v = muni[mname]
            for dname, code in sorted(v["districts"].items(), key=lambda kv: -len(kv[0])):
                if dname in t:
                    return {"code": code, "place": f"{mname}{dname}", "level": "区", "source": t[:30]}
            return {"code": v["general"], "place": mname, "level": "市通用码（没匹配到区）", "source": t[:30]}
        if cand:
            cand.sort()
            _, _, prov, c, code = cand[0]
            return {"code": code, "place": f"{prov}{c}", "level": "地级市", "source": t[:30]}
    pin = None
    for raw in texts:       # 第二轮：城市简称（海口 = 海口市）、英文/拼音（Haikou）
        t = re.sub(r"\s+", "", unicodedata.normalize("NFKC", str(raw or "")))
        if not t:
            continue
        for prov, c, code in sorted(cities, key=lambda x: -len(x[1])):
            short = c[:-1] if c.endswith("市") else (c[:2] if c.endswith(("自治州", "自治县")) else "")
            k_ = t.find(short) if len(short) >= 2 else -1
            if k_ >= 0 and t[k_ + len(short): k_ + len(short) + 1] not in tuple("路街道巷弄区县镇"):      # 南京路 ≠ 南京市
                return {"code": code, "place": f"{prov}{c}", "level": "地级市（简称匹配）", "source": t[:30]}
        if re.search(r"[A-Za-z]{3,}", t):
            if pin is None:
                try:
                    from pypinyin import lazy_pinyin
                    pin = [(prov, c, code, "".join(lazy_pinyin(c[:-1] if c.endswith("市") else c)).lower()) for prov, c, code in cities]
                    pin = [x for x in pin if len(x[3]) >= 4]
                except Exception:
                    pin = []
            tl = t.lower()
            for prov, c, code, py in sorted(pin, key=lambda x: -len(x[3])):
                if py in tl:
                    return {"code": code, "place": f"{prov}{c}", "level": "地级市（英文/拼音匹配）", "source": t[:30]}
    for raw in texts:       # 兜底：只认得省 → 省级默认邮编
        t = re.sub(r"\s+", "", unicodedata.normalize("NFKC", str(raw or "")))
        for prov, code in PROVINCE_DEFAULT.items():
            if prov in t or (len(_prov_short(prov)) >= 2 and _prov_short(prov) in t and prov not in MUNICIPALITIES):
                return {"code": code, "place": prov, "level": "省级默认邮编（地级市没匹配到，兜底）", "source": t[:30]}
    return None


def resolve_postal(vals_address="", vals_city=""):
    ct = CONFIG.get("ctrip") or {}
    return lookup_postal(ct.get("address"), CONFIG.get("gi_address"), vals_address,
                         CONFIG.get("hotel_name"), vals_city)


def zip_code_step(page, vals):
    """General info 的 Zip code：按内置邮编表匹配并填入（已有不同的 6 位邮编则不覆盖，只提醒）"""
    info = resolve_postal(vals.get("address") or "", vals.get("city") or "")
    f = css_first(page, "input[name=zip], input[name*=zip i], input[id*=zip i], input[name*=postcode i], input[name*=postal i]") \
        or table_field(page, "Zip code") or table_field(page, "Postcode") or field(page, [r"zip ?code|post(al)? ?code"])
    if f is None:
        note("General info 页面没找到 Zip code 输入框" + (f"，请手动填 {info['code']}" if info else "，也没匹配到邮编"))
        return
    try:
        cur = f.input_value().strip()
    except Exception:
        cur = ""
    if info is None:
        note(f"邮编表没有匹配到这家的城市/区（Zip code 现为「{cur or '空'}」），请手动填写，脚本不猜")
        REPORT.append(("Zip code", cur or "空", "未匹配，手动"))
        return
    code = info["code"]
    if "兜底" in info["level"]:
        note(f"邮编只匹配到省级默认值 {code}（{info['place']}），请核对是否需要改成更精确的邮编")
    print(f"  邮编（内置邮编表）：{code} ｜ {info['place']} ｜ 匹配级别：{info['level']}")
    REPORT.append(("Zip code", cur or "空", f"{code}（{info['place']}）"))
    if cur == code:
        print("  ✔ Zip code 已经是该值")
        return
    if cur and re.fullmatch(r"\d{4,6}", cur):
        note(f"Zip code 后台已有「{cur}」，和邮编表「{code}（{info['place']}）」不同；没有覆盖，请核对")
        return
    highlight(f)
    if DRY_RUN:
        print(f"[仅检查] 正式运行时：Zip code 填 {code}")
        return
    if not fill_verified(f, code):
        note(f"Zip code 没能自动填入，请手动填 {code}")
    else:
        print(f"    Zip code = {code}")


# ================= adhoc：星级 / Accommodation type =================
ROWSEL_JS = r"""
(a) => {
  const norm = s => (s || '').replace(/\s+/g, ' ').trim();
  const vis = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  document.querySelectorAll('[data-adhoc]').forEach(e => e.removeAttribute('data-adhoc'));
  const rx = new RegExp(a.label, 'i');
  const labs = [...document.querySelectorAll('td, th, div, span, label, dt, b, strong')].filter(e => {
    const t = norm([...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join(' '));
    return t.length < 40 && rx.test(t);
  });
  if (!labs.length) return {found: false};
  const lab = labs[0];
  let row = lab;
  for (let k = 0; k < 4 && row.parentElement; k++) {
    if (row.querySelector('select, input') || norm(row.innerText).length > norm(lab.innerText).length + 1) break;
    row = row.parentElement;
  }
  try { row.scrollIntoView({block: 'center'}); } catch (e) {}
  const sel = [...row.querySelectorAll('select')].filter(vis)[0];
  if (sel) sel.setAttribute('data-adhoc', 'sel');
  const radios = [...row.querySelectorAll('input[type=radio]')].map(r => {
    const l = (r.id && document.querySelector('label[for="' + r.id + '"]')) || r.closest('label');
    return {text: norm(l ? l.innerText : (r.nextSibling ? r.nextSibling.textContent : '')), checked: r.checked};
  });
  return {found: true, text: norm(row.innerText).slice(0, 200),
          cur: sel && sel.options[sel.selectedIndex] ? norm(sel.options[sel.selectedIndex].text) : '',
          options: sel ? [...sel.options].map(o => norm(o.text)) : [], radios};
}
"""


def read_row(page, label):
    for r_ in roots(page):
        try:
            x = r_.evaluate(ROWSEL_JS, {"label": label})
        except Exception:
            continue
        if x and x.get("found"):
            return r_, x
    return None, None


STAR_LABEL_RX = r"^(?:bookings?|booking\.com|property|hotel)?\s*(?:star\s*)?rating\b|^stars?\b|星级"
STAR_OPT_JS = r"""
() => {
  const norm = s => (s || '').replace(/\s+/g, ' ').trim();
  const vis = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  document.querySelectorAll('[data-adhoc]').forEach(e => e.removeAttribute('data-adhoc'));
  const sels = [...document.querySelectorAll('select')].filter(vis).filter(s => {
    const o = [...s.options].map(x => norm(x.text)).join('|');
    return /select the rating/i.test(o) || /\b[1-5]\s*-?\s*stars?\b/i.test(o) || /rating/i.test((s.name || '') + (s.id || ''));
  });
  if (!sels.length) return {found: false};
  const sel = sels[0];
  sel.setAttribute('data-adhoc', 'sel');
  try { sel.scrollIntoView({block: 'center'}); } catch (e) {}
  const row = sel.closest('tr') || sel.parentElement;
  return {found: true, text: norm(row ? row.innerText : '').slice(0, 200),
          cur: sel.options[sel.selectedIndex] ? norm(sel.options[sel.selectedIndex].text) : '',
          options: [...sel.options].map(o => norm(o.text)), radios: []};
}
"""


def read_star_by_options(page):
    for r_ in roots(page):
        try:
            x = r_.evaluate(STAR_OPT_JS)
        except Exception:
            continue
        if x and x.get("found"):
            return r_, x
    return None


def _star_selected(el):
    try:
        return el.evaluate("e => e.options[e.selectedIndex] ? e.options[e.selectedIndex].text.trim() : ''")
    except Exception:
        return ""


def _star_selects(page):
    """重新找一遍星级下拉框（不依赖之前打的标记，也不要求可见）：返回 [(locator, 选项文字列表)]"""
    out = []
    for r_ in roots(page):
        try:
            sels = r_.locator("select")
            for i in range(min(sels.count(), 60)):
                el = sels.nth(i)
                try:
                    opts = el.evaluate("e => [...e.options].map(o => (o.text || '').replace(/\\s+/g, ' ').trim())")
                    meta = el.evaluate("e => (e.name || '') + ' ' + (e.id || '')")
                except Exception:
                    continue
                joined = "|".join(opts)
                if re.search(r"select the rating", joined, re.I) or re.search(r"\b[1-5]\s*-?\s*stars?\b", joined, re.I) or re.search(r"rating|star", meta, re.I):
                    out.append((el, opts))
        except Exception:
            continue
    return out


def set_star(root, x, n):
    """把星级写进下拉框，写完读回核对。失败时说清楚原因：没找到位置 / 找到了但没有这个选项 / 找到了但写不进去"""
    page = STATE.get("page")
    found = _star_selects(page) if page is not None else []
    if not found:
        print("  ✘ 星级写入失败原因：【没找到位置】页面上没有识别到星级下拉框（<select>）")
        note("星级没写入：脚本没找到星级下拉框（位置没识别到），请手动选")
        return False
    el, opts = found[0]
    want = re.compile(rf"(?<!\d){n}\s*-?\s*(?:stars?|星)|^\s*{n}\s*$", re.I)
    def _dots(o):
        return len(re.findall(r"[●★⭑⭐]", o)) if re.sub(r"[●★⭑⭐\s]", "", o) == "" else 0
    label = next((o for o in opts if _dots(o) == n), None) or next((o for o in opts if want.search(o)), None) \
        or next((o for o in opts if re.search(rf"(?<!\d){n}(?!\d)", o)), None)
    if label is None:
        print(f"  ✘ 星级写入失败原因：【找到了下拉框，但选项里没有 {n}】选项是：{opts}")
        note(f"星级没写入：下拉框的选项里没有 {n} 星（选项：{opts}），请手动选")
        return False
    try:
        if not el.is_enabled():
            print("  ✘ 星级写入失败原因：【找到了下拉框，但它是灰的（不可编辑）】")
            note("星级没写入：星级下拉框是灰的（不可编辑），请确认权限或手动处理")
            return False
    except Exception:
        pass

    def ok():
        t_ = _star_selected(el) or ""
        return _dots(t_) == n or (not _dots(t_) and bool(re.search(rf"(?<!\d){n}(?!\d)", t_)))
    attempts = [
        ("按文字选", lambda: el.select_option(label=label)),
        ("按序号选", lambda: el.select_option(index=opts.index(label))),
        ("按值选", lambda: el.select_option(value=el.evaluate("(e, t) => { const o = [...e.options].find(o => (o.text || '').replace(/\\s+/g, ' ').trim() === t); return o ? o.value : ''; }", label))),
        ("直接改 selectedIndex", lambda: el.evaluate("(e, t) => { const i = [...e.options].findIndex(o => (o.text || '').replace(/\\s+/g, ' ').trim() === t); e.selectedIndex = i; }", label)),
        ("键盘输入数字", lambda: (el.focus(), el.press(str(n)))),
        ("键盘方向键", lambda: (el.focus(), el.press("Home"), [el.press("ArrowDown") for _ in range(opts.index(label))])),
    ]
    errs = []
    for k, (nm, fn) in enumerate(attempts, 1):
        try:
            highlight(el)
            fn()
            fire_events(el)
            page.wait_for_timeout(400)
            if ok():
                print(f"  已把星级设为 {_star_selected(el)}（{nm}，已读回确认）")
                return True
            errs.append(f"{nm}：执行了但读回是「{_star_selected(el)}」")
        except Exception as e:
            errs.append(f"{nm}：{type(e).__name__} {(str(e).splitlines() or [''])[0][:80]}")
    print("  ✘ 星级写入失败原因：【找到了下拉框、也有这个选项，但写不进去】逐个尝试的结果：")
    for e_ in errs:
        print(f"     - {e_}")
    note(f"星级没写入：找到了下拉框但写不进去（已试 {len(attempts)} 种写法），请手动选 {n} 星；详情见上面的尝试记录")
    try:
        dump_page(page)
    except Exception:
        pass
    return False


def star_check(page):
    """后台 Star rating 和携程星级对照：后台没设置且携程有星级 → 写入；已有但不一致 → 只提醒"""
    root, x = read_row(page, STAR_LABEL_RX)
    if x is None or not (x.get("options") or x.get("radios")):
        x2 = read_star_by_options(page)      # 兜底：按下拉选项找（含 star / Select the rating）
        if x2 is not None:
            root, x = x2
    ct = (CONFIG.get("ctrip") or {}).get("star")
    if x is None:
        note("General info 页面上没找到 Star rating，请手动核对星级" + (f"（携程：{ct} 星）" if ct else ""))
        return
    cur_txt = x["cur"] or " ".join(r_["text"] for r_ in x["radios"] if r_["checked"])
    if not (x["cur"] or x["radios"]):
        cur_txt = x["text"]
    dots = len(re.findall(r"[●★⭑⭐]", cur_txt or ""))      # 后台用圆点个数表示星级：●●● = 3 星
    if not dots and re.search(r"select|choose|please|^\W*$|请选择|--", cur_txt or "", re.I) and not re.search(r"\d", cur_txt or ""):
        cur_txt = ""      # “-- Select the rating --” 是占位文字：星级尚未设置
    m = re.search(r"[0-5]", cur_txt or "")
    cur = dots or (int(m.group(0)) if m else None)      # Unrated / 占位文字 → None（未设置）
    print(f"  星级（Bookings rating）：后台 {cur_txt or '（未设置：-- Select the rating --）'} ｜ 携程 {ct or '（没读到）'}")
    REPORT.append(("Star rating", cur_txt or "（空）", f"携程 {ct or '未读到'}"))
    # —— 星级：店名/地址确认完之后，在这里手动确认星级（输入数字），和其余内容一起随 General info 一次保存 ——
    default = ct if (ct and not cur) else None
    target = None
    if not DRY_RUN:
        flush_stdin()
        hint = f"回车 = {'写入 ' + str(default) + ' 星' if default else ('保持现状 ' + str(cur) + ' 星' if cur else '先不设置')}"
        while True:
            ans = input(f"\n星级（Bookings rating）：后台现在 {cur_txt or '未设置'}" + (f"，携程 {ct} 星" if ct else "")
                        + f"\n   输入 1-5 的数字（{hint}）：").strip()
            if ans == "":
                target = default
                break
            if re.fullmatch(r"[1-5]", ans):
                target = int(ans)
                break
            print("  请输入 1 到 5 的数字，或直接回车。")
    else:
        target = default
        print("  [仅检查] 正式运行时会让你在这里输入星级数字")
    if target is None:
        if cur and ct and cur != ct:
            note(f"星级不一致：后台 {cur} 星 ≠ 携程 {ct} 星，已保持后台现状，请核对")
        elif not cur:
            note("星级仍未设置（没有输入数字），请之后手动补上")
        else:
            print(f"  ✔ 星级保持 {cur} 星")
    elif target == cur:
        print(f"  ✔ 星级已经是 {cur} 星")
    elif DRY_RUN:
        print(f"[仅检查] 正式运行时：星级设为 {target} 星")
    elif set_star(root, x, target):
        REPORT.append(("Star rating（写入，随 General info 一起保存）", cur_txt or "空", f"{target} 星"))
    else:
        pass          # 原因和 note 已由 set_star 给出


def accommodation_type(page):
    """Accommodation type 要是 Hotel；不是就选 Hotel（随 General info 一起保存）"""
    root, x = read_row(page, r"^accommodation type|^property type")
    if x is None:
        note("General info 页面上没找到 Accommodation type，请手动检查是不是 Hotel")
        return
    cur = x["cur"] or " ".join(r_["text"] for r_ in x["radios"] if r_["checked"]) or re.sub(r"(?i)accommodation type|property type", "", x["text"]).strip()
    print(f"  Accommodation type：{cur or '（空）'}")
    REPORT.append(("Accommodation type", cur or "（空）", "Hotel"))
    if re.fullmatch(r"\s*hotel\s*", cur or "", re.I):
        print("  ✔ 已经是 Hotel")
        return
    if DRY_RUN:
        print("[仅检查] 正式运行时：Accommodation type 选 Hotel")
        return
    el = root.locator('[data-adhoc="sel"]').first if x["options"] else None
    hits = [o for o in x["options"] if re.fullmatch(r"\s*hotel\s*", o, re.I)]
    if el is None or not hits:
        note(f"Accommodation type 现在是「{cur or '空'}」，没能自动选成 Hotel（下拉里没有 Hotel 选项或不是下拉框），请手动设置")
        return
    try:
        el.select_option(label=hits[0])
        fire_events(el)
        print(f"  已把 Accommodation type 改成 Hotel（原来：{cur or '空'}）")
    except Exception as e:
        note(f"Accommodation type 选 Hotel 没成功（{type(e).__name__}），请手动设置")




# ================= 第 1 步：General info =================
def read_general(page):
    """读 General info 里的 Property name / Address / City 输入框；返回 (值字典, 输入框字典)"""
    boxes = {}
    for key, label, rx in (("name", "Property name", r"^property name"), ("address", "Address", r"^address"), ("city", "City", r"^city")):
        boxes[key] = table_field(page, label) or field(page, [rx])
    vals = {}
    for k, el in boxes.items():
        try:
            vals[k] = el.input_value().strip() if el is not None else None
        except Exception:
            vals[k] = None
    return vals, boxes


def confirm_text(label, draft):
    """试运行只显示；正式写入时：回车采用草稿，或输入你要用的内容"""
    if DRY_RUN:
        print(f"  {label}：{draft or '（无草稿）'}")
        return draft
    flush_stdin()
    while True:
        ans = input(f"\n{label}\n   草稿：{draft or '（无）'}\n   回车采用草稿，或输入你要用的内容：").strip()
        if ans or draft:
            return ans or draft
        print("  内容不能为空。")


def open_translate_popup(context, page):
    """点 translate 下面的「+」→ 新窗口 Hotel texts。返回 (窗口页面, 是否新开的窗口)"""
    plus = first_visible(page, [
        lambda r: r.locator("xpath=//*[normalize-space(text())='translate']/following::*[normalize-space(text())='+'][1]"),
        lambda r: r.locator("xpath=//td[contains(normalize-space(.),'translate')]//*[normalize-space(text())='+']"),
    ])
    if plus is None:
        pause("没找到 translate 下方的「+」，请手动点击它打开 Hotel texts 窗口（打开后按 Enter）")
        return (context.pages[-1], context.pages[-1] is not page)
    before = list(context.pages)
    highlight(plus)
    plus.click()
    new = []
    deadline = time.time() + 8
    while time.time() < deadline and not new:
        new = [p for p in context.pages if p not in before]
        if not new:
            page.wait_for_timeout(300)
    if new:
        pg = new[-1]
        pg.wait_for_load_state("domcontentloaded")
        pg.bring_to_front()
        arm_dialog(pg)
        pg.wait_for_timeout(1000)
        return pg, True
    page.wait_for_load_state("domcontentloaded")
    page.wait_for_timeout(1000)
    return page, False


def chinese_select(pg):
    """Hotel texts 里的 Language 下拉框：返回 (select 元素, Chinese 选项的 value, 当前是否已选中)"""
    for root in roots(pg):
        for sel in visible(root.locator("select"), limit=20):
            try:
                opts = sel.evaluate("s => [...s.options].map((o, i) => [o.value, o.text.trim(), i === s.selectedIndex])")
            except Exception:
                continue
            hit = next((o for o in opts if re.fullmatch(r"\s*chinese\s*", o[1], re.I)), None) or \
                next((o for o in opts if re.match(r"\s*chinese\b", o[1], re.I) and not re.search(r"tradition|taiwan|hong ?kong", o[1], re.I)), None)
            if hit:
                return sel, hit[0], hit[2]
    return None, None, False


def translation_step(context, page, zh):
    """第 1 步的 3)：点「+」→ 语言选 Chinese → 填中文 Hotel name / Address / City → Save + Back"""
    pg, is_new = open_translate_popup(context, page)
    STATE["page"] = pg
    if not has_text(pg, r"Hotel texts|Text / translations"):
        pause("这个窗口不是 Hotel texts 页面，请手动打开 translate 的「+」窗口（打开后按 Enter）")
        pg = context.pages[-1]
    sel, val, already = chinese_select(pg)
    btn_rx = re.compile(r"save\s*\+\s*back", re.I)
    save_btn = first_visible(pg, [lambda r: r.locator("input[type=submit], input[type=button], button").filter(has_text=btn_rx),
                                  lambda r: r.locator("input[value*='Save' i][value*='Back' i]"),
                                  lambda r: r.get_by_role("button", name=btn_rx)])
    REPORT.append(("Hotel texts：Language", "找到下拉框" if sel is not None else "没找到", "选 Chinese"))
    if sel is None or save_btn is None:
        print(f"  Language 下拉框：{'有' if sel is not None else '无'} ｜ Save + Back：{'有' if save_btn is not None else '无'}")
    if DRY_RUN:
        print("[仅检查] 已打开 Hotel texts 窗口，不选语言、不填写、不保存")
        if is_new and not pg.is_closed():
            pg.close()
        page.bring_to_front()
        STATE["page"] = page
        return "已检查"
    if sel is None:
        pause("没找到 Language 下拉框，请手动选 Chinese")
    elif not already:
        highlight(sel)
        sel.select_option(value=val)
        pg.wait_for_load_state("domcontentloaded")
        pg.wait_for_timeout(1500)            # 选语言后页面可能刷新，之后重新定位输入框
    bad = []
    for key, label, rx in (("name", "Hotel name", r"^hotel name"), ("address", "Address", r"^address"), ("city", "City", r"^city")):
        el = table_field(pg, label) or field(pg, [rx])
        if el is None:
            bad.append(label)
            continue
        highlight(el)
        if not fill_verified(el, zh[key]):
            bad.append(label)
        else:
            print(f"    Hotel texts（Chinese）{label} = {zh[key]}")
            REPORT.append((f"Hotel texts: {label}", "-", zh[key]))
    if bad:
        pause("Hotel texts 里这些框没能自动填好，请手动填中文：" + " / ".join(bad))
    save_btn = save_btn or find_scrolling(pg, [lambda r: r.locator("input[type=submit], input[type=button], button").filter(has_text=btn_rx),
                                               lambda r: r.locator("input[value*='Save' i][value*='Back' i]")])
    if save_btn is None:
        pause("没找到 Save + Back，请手动点击")
    else:
        highlight(save_btn)
        print("  点击：Save + Back")
        save_btn.click()
        pg.wait_for_timeout(2500)
    if is_new and not pg.is_closed():
        if has_text(pg, r"Hotel texts"):
            pause("Hotel texts 窗口还没有关闭，请确认已保存（必要时手动点 Save + Back）")
        if not pg.is_closed():
            pg.close()
    page.bring_to_front()
    STATE["page"] = page
    return "已完成"


TIME_SELECTS_JS = r"""
() => {
  document.querySelectorAll('[data-atour-time]').forEach(e => e.removeAttribute('data-atour-time'));
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_TEXT);
  let group = null, n;
  const cnt = {in: 0, out: 0}, info = [];
  while ((n = w.nextNode())) {
    if (n.nodeType === 3) {
      const p = n.parentElement;
      if (!p || ['SCRIPT', 'STYLE', 'OPTION', 'SELECT'].includes(p.tagName)) continue;
      const t = n.textContent.replace(/\s+/g, ' ').trim();
      if (!t || t.length > 60) continue;
      if (/check[- ]?in/i.test(t)) group = 'in';
      else if (/check[- ]?out/i.test(t)) group = 'out';
      continue;
    }
    if (n.tagName !== 'SELECT') continue;
    const opts = [...n.options].map(o => o.text.trim());
    if (!opts.some(t => /select time/i.test(t)) && !opts.some(t => /\d{1,2}[:.]00/.test(t))) continue;
    const hint = (n.name || '') + ' ' + (n.id || '');
    let g = group;
    if (/check.?in|checkin|arriv/i.test(hint)) g = 'in';
    else if (/check.?out|checkout|depart/i.test(hint)) g = 'out';
    if (!g) continue;
    cnt[g] += 1;
    const key = g + cnt[g];
    n.setAttribute('data-atour-time', key);
    info.push({key, name: n.name || '', cur: n.options[n.selectedIndex] ? n.options[n.selectedIndex].text.trim() : ''});
  }
  return {cnt, info};
}
"""

T_14 = re.compile(r"(?<![\d:])(?:14[:.]00|0?2(?:[:.]00)?\s*p\.?\s*m\.?)", re.I)
T_12 = re.compile(r"(?<![\d:])(?:12[:.]00(?!\s*a\.?\s*m)|12\s*noon)", re.I)
T_SELECT = re.compile(r"select time", re.I)


def time_settings(page):
    """Check-in：from 14:00，until 最上面的 Select time；Check-out：from 最上面的 Select time，until 12:00"""
    info, root_hit = None, None
    for r_ in roots(page):
        try:
            res = r_.evaluate(TIME_SELECTS_JS)
        except Exception:
            continue
        if res and res["info"]:
            info, root_hit = res, r_
            break
    if not info or info["cnt"].get("in") != 2 or info["cnt"].get("out") != 2:
        got = info["cnt"] if info else {}
        REPORT.append(("Check-in/out 时间", f"识别到的下拉框数 {got or '0'}", "请手动设置"))
        pause("没能准确识别 Check-in / Check-out 的 4 个时间下拉框（应是各 2 个），请手动设置：Check-in from 14:00 / until Select time；"
              "Check-out from Select time / until 12:00")
        return
    plan = [("in1", "Check-in from", T_14, "14:00"), ("in2", "Check-in until", T_SELECT, "Select time（最上方）"),
            ("out1", "Check-out from", T_SELECT, "Select time（最上方）"), ("out2", "Check-out until", T_12, "12:00")]
    cur_of = {i["key"]: i["cur"] for i in info["info"]}
    for key, label, rx, shown in plan:
        el = root_hit.locator(f'[data-atour-time="{key}"]').first
        opts = el.evaluate("s => [...s.options].map(o => [o.value, o.text.trim()])")
        if rx is T_SELECT:
            idx = 0 if T_SELECT.search(opts[0][1]) else next((i for i, o in enumerate(opts) if T_SELECT.search(o[1])), None)
        else:
            hits = [i for i, o in enumerate(opts) if rx.search(o[1])]
            idx = hits[0] if hits else None
            if len(hits) > 1:
                print(f"    {label}：有 {len(hits)} 个选项都像 {shown}（{', '.join(opts[i][1] for i in hits)}），取第一个")
        REPORT.append((label, cur_of.get(key) or "空", shown))
        if idx is None:
            note(f"{label}：下拉框里找不到 {shown}（选项：{', '.join(o[1] for o in opts[:12])}…），请手动选")
            continue
        print(f"    {label}：{cur_of.get(key) or '空'} → {opts[idx][1]}")
        if not DRY_RUN:
            el.select_option(index=idx)
            page.wait_for_timeout(300)
            if el.evaluate("s => s.selectedIndex") != idx:
                note(f"{label} 没选成功，请手动选 {shown}")


def city_from_address(addr):
    """上海市闵行区纪翟路988号 → 上海市；浙江省杭州市西湖区… → 杭州市；找不到返回空"""
    a_ = re.sub(r"\s+", "", unicodedata.normalize("NFKC", addr or ""))
    a_ = re.sub(r"^中国|^中华人民共和国", "", a_)
    for m_ in ("北京市", "天津市", "上海市", "重庆市"):
        if a_.startswith(m_):
            return m_
    a_ = re.sub(r"^[\u4e00-\u9fff]{2,7}?(?:省|自治区)(?=.)", "", a_)
    m = re.match(r"^[\u4e00-\u9fff]{1,8}?(?:自治州|地区|盟|市)", a_)
    return m.group(0) if m else ""


def city_from_name(name):
    """从店名里认城市：品牌后面一般就是城市，例如 汉庭天津西站商业大学酒店 → 天津市；认不出返回空"""
    n_ = re.sub(r"\s+", "", unicodedata.normalize("NFKC", name or ""))
    rest = n_
    for b_ in sorted(BRANDS, key=len, reverse=True):
        if rest.startswith(b_):
            rest = rest[len(b_):]
            break
    rest = re.sub(r"^(?:优佳|\d+\.?\d*|plus|PLUS|酒店|\s)+", "", rest)
    names = []
    for prov, v in POSTAL_DATA["全国"].items():
        if "districts" in v:
            names.append((prov[:-1], prov))
        elif "cities" in v:
            for c in v["cities"]:
                names.append((re.sub(r"(市|地区|盟)$", "", c) if len(c) > 2 else c, c))
                if c.endswith(("自治州", "自治县")) and len(c) > 4:
                    names.append((c[:2], c))
    names = [(k, full) for k, full in names if len(k) >= 2]
    names.sort(key=lambda kv: -len(kv[0]))
    for src in (rest, n_):
        for k, full in names:
            if src.startswith(k):
                return full if full.endswith(("市", "州", "地区", "盟")) else full + "市"
    for k, full in names:          # 最后：店名里任何位置出现的城市（最靠前的）
        i = n_.find(k)
        if i >= 0 and i <= 8:
            return full
    return ""


def general_info(context, page):
    """先把英文写进 General info 并保存；再点 translate 的「+」填中文并 Save + Back。
    后台里已经是英文时：英文不动，中文用粘贴数据里的店名/地址（城市从地址里取）照样填进 Hotel texts"""
    page = open_page(page, "general_info")
    vals, boxes = read_general(page)
    if any(v is None for v in vals.values()):
        print(f"  没找到输入框：{[k for k, v in vals.items() if v is None]}")
        pause("General info 里没找到 Property name / Address / City 输入框，请手动处理后按 Enter")
        return "手动处理"
    print(f"  后台现有：Property name = {vals['name']} ｜ Address = {vals['address']} ｜ City = {vals['city']}")
    given = (CONFIG.get("address") or "").strip()       # 粘贴数据里的地址（表格为准）
    if given:
        CONFIG["gi_address"] = given                    # 营业执照地址比对用：以你粘贴的地址为准
        if re.search(CJK, vals["address"] or "") and clean_address(given) != clean_address(vals["address"]):
            note(f"粘贴的地址「{given}」和后台现有地址「{vals['address']}」不一致；翻译和执照比对用粘贴的地址，请核对")
    elif re.search(CJK, vals["address"] or ""):
        CONFIG["gi_address"] = vals["address"]      # 营业执照地址比对用（改成英文之前的中文原址）
    if CONFIG.get("hotel_name") and CONFIG["hotel_name"] != vals["name"] and re.search(CJK, vals["name"]):
        note(f"后台 Property name「{vals['name']}」和你输入的店名「{CONFIG['hotel_name']}」不一致，以后台现有内容为准，请核对")

    backend_cjk = bool(re.search(CJK, vals["name"] + vals["address"] + vals["city"]))
    zh = en = None
    fill_en = backend_cjk           # 后台有中文 → 先把英文写进 General info；后台已是英文 → 英文不动
    if backend_cjk:
        _src = given or vals["address"]
        zh = {"name": vals["name"], "address": clean_address(_src) or _src, "city": vals["city"]}
        print(f"  中文地址（去掉省市区；来源：{'粘贴数据' if given else '后台'}）：{_src} → {zh['address']}")
    else:
        # 后台里已经是英文：中文改用粘贴数据（店名、地址；城市从地址里取），仍然要填进 Hotel texts
        cn_name = CONFIG.get("hotel_name") or ""
        cn_city = city_from_address(given) or city_from_name(cn_name)
        zh = {"name": cn_name, "address": clean_address(given) or given, "city": cn_city}
        note("后台 Property name / Address / City 已经是英文，英文保持不动；中文改用你粘贴的店名/地址填进 Hotel texts"
             + ("" if (cn_name and given) else "（粘贴数据里缺店名或地址，下面请手动输入中文）"))
        print(f"  中文（来自粘贴数据）：店名 {zh['name'] or '（空）'} ｜ 地址 {zh['address'] or '（空）'} ｜ 城市 {zh['city'] or '（空）'}")
    if not DRY_RUN:
        print("\n" + "-" * 60 + "\n★ 下面是自动生成的英文/中文草稿（拼音直译，品牌、地标常常不准）。\n"
              "  请逐项看一眼：直接回车 = 采用草稿；要改就输入你要用的内容再回车。\n" + "-" * 60)
    zh["address"] = confirm_text("Hotel texts 里要填的【中文地址】（只留道路和门牌）", zh["address"])
    if not backend_cjk:
        zh["name"] = confirm_text("Hotel texts 里要填的【中文店名】", zh["name"])
        if not zh["city"]:
            zh["city"] = city_from_name(zh["name"]) or city_from_address(zh["address"])
            if zh["city"]:
                print(f"  中文城市草稿：从店名/地址里识别为「{zh['city']}」")
        zh["city"] = confirm_text("Hotel texts 里要填的【中文城市】", zh["city"])
    if fill_en:
        drafts = english_drafts(vals["name"], zh["address"], vals["city"])
        print(f"  中文原名：{vals['name']}")
        en = {"name": confirm_text("英文店名", drafts["name"]),
              "address": confirm_text("英文地址", drafts["address"]),
              "city": confirm_text("英文城市", drafts["city"])}
        REPORT.append(("Property name（先写英文）", vals["name"], en["name"]))
        REPORT.append(("Address（先写英文）", vals["address"], en["address"]))
        REPORT.append(("City（先写英文）", vals["city"], en["city"]))
        if DRY_RUN:
            print("[仅检查] 不改成英文")
        else:
            bad = []
            for key, label in (("name", "Property name"), ("address", "Address"), ("city", "City")):
                el = boxes.get(key)
                highlight(el)
                if el is None or not fill_verified(el, en[key]):
                    bad.append(label)
                else:
                    print(f"    {label} = {en[key]}")
            if bad:
                pause("这些框没能自动改成英文，请手动填写：" + " / ".join(bad) + f"（英文：{en}）")
    # Estimated by Booking.com
    cb = checkbox(page, [r"estimated by booking"]) or first_visible(page, [
        lambda r: r.locator("xpath=//*[contains(normalize-space(.),'Estimated by Booking')]/preceding::input[@type='checkbox'][1]"),
        lambda r: r.locator("xpath=//*[contains(normalize-space(.),'Estimated by Booking')]//input[@type='checkbox']")])
    if cb is None:
        pause("未找到 Estimated by Booking.com，请手动勾选")
    else:
        highlight(cb)
        REPORT.append(("Estimated by Booking.com", "已勾选" if cb.is_checked() else "未勾选", "勾选"))
        if not DRY_RUN:
            cb.check()
    print("  ---- Zip code（内置邮编表）----")
    zip_code_step(page, vals)          # 同 adhoc：按内置邮编表填 Zip code
    star_check(page)                   # 同 adhoc：Bookings rating（-- Select the rating -- 视为未设置）
    accommodation_type(page)           # 同 adhoc：Accommodation type = Hotel
    time_settings(page)
    result = save(page, "General info：英文名称/地址/城市（后台为中文时）+ Zip code + Accommodation type + Estimated by Booking.com + 入住退房时间", near=boxes.get("name"))
    SUMMARY["1a General info 英文 + 邮编 + 勾选 + 时间"] = result
    if zh and zh.get("name") and zh.get("address") and zh.get("city"):      # 保存之后，再填中文（Hotel texts → Save + Back）
        page = open_page(page, "general_info")
        SUMMARY["1b Hotel texts 中文"] = translation_step(context, page, zh)
        if en and not DRY_RUN:
            page = open_page(page, "general_info")       # 最后重新载入，读回核对英文还在
            v3, _ = read_general(page)
            for key, label in (("name", "Property name"), ("address", "Address"), ("city", "City")):
                if v3.get(key) == en[key]:
                    print(f"  ✔ 读回一致：{label} = {v3[key]}")
                else:
                    note(f"最后读回的 {label} 是「{v3.get(key)}」，应为「{en[key]}」，请到后台核对")
    else:
        note("中文店名/地址/城市没有填全，Hotel texts 里的中文没有填，请手动处理")
        SUMMARY["1b Hotel texts 中文"] = "手动处理"
    return result


# ================= Internet policy / 付款方式（沿用亚朵） =================
def policy_edit_old(page, section_rx, index):
    rx = re.compile(r"^\s*edit\s*$", re.I)
    edits = []
    for root in roots(page):
        edits = visible(root.get_by_role("button", name=rx)) or visible(root.get_by_role("link", name=rx))
        if edits:
            break
    pick = None
    for e in edits:
        try:
            box = e.locator("xpath=ancestor::*[self::section or self::div][.//h2 or .//h3 or .//h4][1]")
            if box.count() and re.search(section_rx, box.first.inner_text()[:300], re.I):
                pick = e
                break
        except Exception:
            pass
    if pick is None and len(edits) >= index:
        pick = edits[index - 1]
    if pick is None:
        return False
    click_el(page, pick, wait=1500)
    return True


PE_JS = r"""
(a) => {
  const norm = s => (s || '').replace(/\s+/g, ' ').trim();
  const vis = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  document.querySelectorAll('[data-hz-pe]').forEach(e => e.removeAttribute('data-hz-pe'));
  const own = e => norm([...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join(' '));
  const sec = new RegExp(a.sec, 'i');
  const heads = [...document.querySelectorAll('h1,h2,h3,h4,h5,legend,th,td,div,span,p,strong,b,label')].filter(e => { const t = own(e); return t && t.length < 90 && sec.test(t) && vis(e); });
  const lab = e => norm(e.innerText || e.value || '') || norm(e.getAttribute('aria-label') || e.getAttribute('title') || '');
  const isEdit = e => /^\s*(edit|\[?\s*edit\s*\])\s*$/i.test(lab(e)) && lab(e).length < 30;
  const rank = e => { const t = e.tagName; const rl = (e.getAttribute('role') || '').toLowerCase();
    return (t === 'BUTTON' || (t === 'INPUT' && /button|submit/i.test(e.type)) || rl === 'button') ? 0 : (t === 'A' ? 1 : 2); };
  for (const h of heads) {
    let box = h;
    for (let k = 0; k < 8 && box; k++, box = box.parentElement) {
      let c = [...box.querySelectorAll('a, button, [role=button], input[type=button], input[type=submit], span, div')].filter(e => vis(e) && isEdit(e));
      c = c.filter(e => !c.some(o => o !== e && e.contains(o)));       // 只留最里面的（不要包着按钮的 div/span）
      if (!c.length) continue;
      const hy = h.getBoundingClientRect().top;
      c.sort((x, y) => rank(x) - rank(y) || Math.abs(x.getBoundingClientRect().top - hy) - Math.abs(y.getBoundingClientRect().top - hy));
      c.slice(0, 3).forEach((e, i) => e.setAttribute('data-hz-pe', String(i + 1)));
      try { c[0].scrollIntoView({block: 'center'}); } catch (e) {}
      return {found: true, head: own(h), label: lab(c[0]), n: Math.min(c.length, 3)};
    }
  }
  return {found: false, heads: heads.map(own).slice(0, 6)};
}
"""


def _modal_open(page):
    """点 Edit 之后有没有真的弹出编辑窗口（出现 Save / Cancel 按钮、弹窗、或下拉/勾选框）"""
    for r_ in roots(page):
        try:
            if visible(r_.locator("[role=dialog], [aria-modal=true], .bui-modal, .modal")):
                return True
            if visible(r_.get_by_role("button", name=re.compile(r"^\s*(Save|Cancel)\s*$", re.I))):
                return True
        except Exception:
            continue
    return False


def policy_edit(page, section_rx, index):
    """Property policies：点所在区块的 Edit。按区块标题就近找，优先真正的 button，点完核对弹窗确实打开了；
    没打开就换成 JS 点击 / 强制点击 / 下一个候选；全部不行再退回按序号点第 index 个 Edit"""
    for attempt in range(3):
        for r_ in roots(page):
            try:
                x = r_.evaluate(PE_JS, {"sec": section_rx})
            except Exception:
                continue
            if not (x and x.get("found")):
                continue
            for n in range(1, x.get("n", 1) + 1):
                el = r_.locator(f"[data-hz-pe='{n}']").first
                for how in ("click", "js", "force"):
                    try:
                        highlight(el)
                        if how == "click":
                            el.click(timeout=3000)
                        elif how == "js":
                            el.evaluate("e => e.click()")
                        else:
                            el.click(force=True, timeout=3000)
                    except Exception:
                        continue
                    page.wait_for_timeout(1500)
                    if _modal_open(page):
                        print(f"  已点击区块「{x.get('head')}」的 Edit（候选 {n}，{how}），弹窗已打开")
                        return True
        if policy_edit_old(page, section_rx, index) and _modal_open(page):
            return True
        try:
            page.mouse.wheel(0, 700)
        except Exception:
            pass
        page.wait_for_timeout(1500)
    return False


def close_modal(page):
    page.keyboard.press("Escape")
    page.wait_for_timeout(600)


def internet_controls(page):
    scope = first_visible(page, [lambda r: r.locator("[role=dialog]"), lambda r: r.locator("[aria-modal=true]")])
    targets = [scope] if scope is not None else [page]
    sels = ("select, [role=combobox], button[aria-haspopup], [aria-haspopup=listbox], input[readonly], "
            "[data-test-id*=select i], [data-testid*=select i]")
    found = []
    for t in targets:
        for root in roots(t):
            for el in visible(root.locator(sels)):
                try:
                    bb = el.bounding_box()
                except Exception:
                    bb = None
                if bb and bb["width"] > 30 and bb["height"] > 10:
                    found.append((bb["x"], bb["y"], el))
    found.sort(key=lambda t: (round(t[1] / 20), t[0]))
    uniq = []
    for x, y, el in found:
        if not any(abs(x - ux) < 10 and abs(y - uy) < 10 for ux, uy, _ in uniq):
            uniq.append((x, y, el))
    return [el for _, _, el in uniq]


def try_choose(page, el, option_rx):
    rx = re.compile(option_rx, re.I)
    try:
        if el.evaluate("e => e.tagName.toLowerCase()") == "select":
            opts = el.evaluate("s => [...s.options].map(o => o.text.trim())")
            hit = next((o for o in opts if rx.search(o)), None)
            if hit is None:
                return False
            if not DRY_RUN:
                el.select_option(label=hit)
            return True
    except Exception:
        return False
    highlight(el)
    try:
        el.click()
    except Exception:
        return False
    page.wait_for_timeout(500)
    opt = first_visible(page, [lambda r: r.get_by_role("option", name=rx),
                               lambda r: r.get_by_role("menuitem", name=rx),
                               lambda r: r.locator("li, [role=option], [role=menuitem], label, div").filter(has_text=rx)])
    if opt is None:
        page.keyboard.press("Escape")
        page.wait_for_timeout(300)
        return False
    try:
        txt = opt.inner_text().strip()
    except Exception:
        txt = ""
    if len(txt) > 80:
        page.keyboard.press("Escape")
        page.wait_for_timeout(300)
        return False
    if DRY_RUN:
        page.keyboard.press("Escape")
        page.wait_for_timeout(300)
    else:
        opt.click()
        page.wait_for_timeout(600)
    return True


def internet_policy(context, page):
    """Internet：前一个框选 Free；右边的框点开后选含 entire property 的选项。"""
    page = open_page(page, "policies")
    if not policy_edit(page, r"internet|wi-?fi", 4):
        pause("未找到 Internet 的 Edit，请手动点击")
    free_ok = entire_ok = False
    for el in internet_controls(page):
        if try_choose(page, el, r"\bfree\b"):
            free_ok = True
            break
    page.wait_for_timeout(500)
    for el in internet_controls(page):
        if try_choose(page, el, r"entire property"):
            entire_ok = True
            break
    REPORT.append(("Internet: free", "已找到选项" if free_ok else "未找到", "选择 Free"))
    REPORT.append(("Internet: entire property", "已找到选项" if entire_ok else "未找到", "选择含 entire property 的选项"))
    if not free_ok or not entire_ok:
        print(f"  （弹窗里识别到 {len(internet_controls(page))} 个选择框；Free {'已处理' if free_ok else '没找到'}，entire property {'已处理' if entire_ok else '没找到'}）")
        pause("Internet policy 选项未完整找到，请手动选择 Free 和 Entire property")
    r = save(page, "Internet = free, entire property")
    if DRY_RUN:
        close_modal(page)
    return r


PAY_JS = r"""
() => {
  const norm = s => (s || '').replace(/\s+/g, ' ').trim();
  const vis = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  document.querySelectorAll('[data-hz-pm]').forEach(e => e.removeAttribute('data-hz-pm'));
  const out = [];
  const els = [...document.querySelectorAll('input[type=checkbox], input[type=radio], [role=checkbox], [role=switch]')];
  els.forEach(e => {
    let lab = null;
    if (e.id) lab = document.querySelector('label[for="' + e.id.replace(/"/g, '\\"') + '"]');
    if (!lab) lab = e.closest('label');
    let t = lab ? norm(lab.innerText) : '';
    if (!t) { let n = e.nextSibling; while (n && !t) { t = norm(n.textContent); n = n.nextSibling; } }
    if (!t) t = norm(e.getAttribute('aria-label') || e.getAttribute('title') || '');
    if (!t && e.parentElement) t = norm(e.parentElement.innerText);
    const shown = vis(e) || (lab && vis(lab));
    if (!shown) return;
    e.setAttribute('data-hz-pm', String(out.length));
    out.push({i: out.length, kind: e.type || e.getAttribute('role'), text: t.slice(0, 80),
              checked: e.checked !== undefined ? e.checked : (e.getAttribute('aria-checked') === 'true'), inputVisible: vis(e)});
  });
  return out;
}
"""

CVC_JS = r"""
() => {
  const norm = s => (s || '').replace(/\s+/g, ' ').trim();
  const vis = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  document.querySelectorAll('[data-hz-cvc]').forEach(e => e.removeAttribute('data-hz-cvc'));
  const labs = [...document.querySelectorAll('td, th, div, span, label, p, b, strong, legend, h3, h4')].filter(e => /cvc|cvv|security code/i.test(norm(e.innerText)) && norm(e.innerText).length < 200 && vis(e));
  if (!labs.length) return {found: false};
  let row = labs[labs.length - 1];
  for (let k = 0; k < 6 && row.parentElement; k++) {
    if (row.querySelector('select, input[type=radio], input[type=checkbox]')) break;
    row = row.parentElement;
  }
  try { row.scrollIntoView({block: 'center'}); } catch (e) {}
  const sel = [...row.querySelectorAll('select')].filter(vis)[0];
  if (sel) { sel.setAttribute('data-hz-cvc', 'sel'); return {found: true, kind: 'select', cur: norm(sel.options[sel.selectedIndex] ? sel.options[sel.selectedIndex].text : ''), options: [...sel.options].map(o => norm(o.text))}; }
  const radios = [...row.querySelectorAll('input[type=radio], input[type=checkbox]')].map((r, i) => {
    const l = (r.id && document.querySelector('label[for="' + r.id.replace(/"/g, '\\"') + '"]')) || r.closest('label');
    r.setAttribute('data-hz-cvc', 'r' + i);
    return {i, text: norm(l ? l.innerText : (r.nextSibling ? r.nextSibling.textContent : r.value)), value: r.value, checked: r.checked, vis: vis(r)};
  });
  return {found: true, kind: 'radio', radios, text: norm(row.innerText).slice(0, 160)};
}
"""


def cvc_yes_in_modal(page):
    """付款方式窗口里的 CVC 问题（如 Collect credit card CVC code?）选 Yes。找不到只提醒，不中断"""
    x, root = None, None
    for r_ in roots(page):
        try:
            x = r_.evaluate(CVC_JS)
        except Exception:
            continue
        if x and x.get("found"):
            root = r_
            break
    if root is None:
        note("付款方式窗口里没找到 CVC 选项，请手动选 Yes（如果这家页面本来就没有这一项可忽略）")
        return
    yes_rx = re.compile(r"^\s*yes\b", re.I)
    if x["kind"] == "select":
        el = root.locator("[data-hz-cvc='sel']").first
        print(f"  CVC 现在：{x['cur'] or '（空）'}")
        REPORT.append(("CVC code", x["cur"] or "空", "Yes"))
        if yes_rx.match(x["cur"] or ""):
            print("  ✔ CVC 已经是 Yes")
            return
        hit = next((o for o in x["options"] if yes_rx.match(o)), None)
        if DRY_RUN:
            print("[仅检查] 正式运行时：CVC 选 Yes")
            return
        try:
            highlight(el)
            el.select_option(label=hit)
            fire_events(el)
        except Exception:
            note("CVC 没能自动选成 Yes，请手动处理")
        return
    yes = next((r_ for r_ in x["radios"] if yes_rx.match(r_["text"] or r_["value"] or "")), None)
    cur = next((r_["text"] for r_ in x["radios"] if r_["checked"]), "")
    print(f"  CVC 现在：{cur or '（未选）'}")
    REPORT.append(("CVC code", cur or "空", "Yes"))
    if yes is None:
        note("CVC 选项里没找到 Yes，请手动处理")
        return
    if yes["checked"]:
        print("  ✔ CVC 已经是 Yes")
        return
    if DRY_RUN:
        print("[仅检查] 正式运行时：CVC 选 Yes")
        return
    el = root.locator(f"[data-hz-cvc='r{yes['i']}']").first
    highlight(el)
    ok = False
    try:
        el.check(timeout=3000)
        ok = True
    except Exception:
        try:
            lab = el.locator("xpath=ancestor::label[1]")
            (lab.first if lab.count() else el).click(timeout=3000, force=True)
            ok = True
        except Exception:
            pass
    if ok:
        fire_events(el)
        print("  CVC → Yes")
    else:
        note("CVC 没能自动选成 Yes，请手动处理")


PAY_RX = {
    "UnionPay credit card": r"union\s*pay.*credit|credit.*union\s*pay|china\s*union.*credit|银联.*信用",
    "UnionPay debit card": r"union\s*pay.*debit|debit.*union\s*pay|china\s*union.*debit|银联.*(借记|储蓄)",
    "Visa": r"\bvisa\b",
    "Cash": r"\bcash\b|现金",
    "Mastercard": r"master\s*card|eurocard",
    "JCB": r"\bjcb\b",
    "American Express": r"american\s*express|amex",
    "Alipay": r"alipay|支付宝",
    "WeChat Pay": r"we\s*chat|weixin|微信",
}
PAY_REVEAL_RX = re.compile(r"(accept|take|allow).{0,30}(credit|debit|card)|(credit|debit).{0,20}card.{0,20}(accepted|payment)|pay.{0,10}by.{0,10}card|^\s*yes\b", re.I)


def read_pay_items(page):
    for r_ in roots(page):
        try:
            items = r_.evaluate(PAY_JS)
        except Exception:
            continue
        if items:
            return r_, items
    return None, []


def click_pay_item(root, it, on=True):
    el = root.locator(f"[data-hz-pm='{it['i']}']").first
    highlight(el)
    if it["inputVisible"]:
        if set_checkbox(el, on):
            return True
    try:
        lab = el.locator("xpath=ancestor::label[1]")
        if lab.count():
            lab.first.click(timeout=3000)
        else:
            el.evaluate("e => e.click()")
        return True
    except Exception:
        return False


def payment_methods(context, page, options):
    """Property policies → Guest payment options 的 Edit → 勾选（按名称/同义词匹配，找不到先尝试展开「接受银行卡」）→ Save（保存前需你确认）"""
    page = open_page(page, "policies")
    if not policy_edit(page, r"payment|accepted cards", 3):
        pause("未找到付款方式的 Edit，请手动点击")
    page.wait_for_timeout(800)

    def find_all():
        root, items = read_pay_items(page)
        found, missing = {}, []
        for opt in options:
            rx = re.compile(PAY_RX.get(opt, re.escape(opt)), re.I)
            hit = next((it for it in items if rx.search(it["text"])), None)
            if hit is None and opt.startswith("UnionPay"):         # 只有一个泛称 UnionPay / 银联 时用它
                gen = [it for it in items if re.search(r"union\s*pay|银联", it["text"], re.I)]
                hit = gen[0] if len(gen) == 1 else None
            if hit is None:
                missing.append(opt)
            else:
                found[opt] = hit
        return root, items, found, missing

    root, items, found, missing = find_all()
    if missing and items:          # 银行卡列表可能要先选「接受信用卡/借记卡」才出现：试着点一下再找
        reveal = next((it for it in items if not it["checked"] and PAY_REVEAL_RX.search(it["text"])
                       and not any(re.search(rx, it["text"], re.I) for rx in PAY_RX.values())), None)
        if reveal is not None:
            print(f"  付款方式列表里没看到 {', '.join(missing)}，先点开「{reveal['text']}」再找")
            if not DRY_RUN and click_pay_item(root, reveal, True):
                page.wait_for_timeout(1200)
                root, items, found, missing = find_all()
    if missing:
        print("  弹窗里能看到的选项：" + (" ｜ ".join(("☑" if it["checked"] else "☐") + it["text"] for it in items) or "（一个都没读到：可能没打开付款方式的编辑窗口）"))
    for opt, it in found.items():
        REPORT.append((f"Payment: {opt}", "已勾选" if it["checked"] else "未勾选", "勾选"))
        print(f"  {opt} ← 「{it['text']}」{'（已勾选）' if it['checked'] else ''}")
        if not DRY_RUN and not it["checked"]:
            if not click_pay_item(root, it, True):
                missing.append(opt)
    if missing:
        dump_page(page)
        pause(f"以下付款方式未找到/没勾上，请手动勾选：{', '.join(missing)}（上面已列出弹窗里能看到的选项，也可把导出的页面结构文件发给维护者）")
    cvc_yes_in_modal(page)          # CVC 选 Yes：就在付款方式这个窗口里，不用去别处找
    r = save(page, f"Guest payment methods: {', '.join(options)}（含 CVC = Yes）", confirm=True)
    if DRY_RUN:
        close_modal(page)
    return r


# ================= Internal 菜单导航 =================
def open_via_menu(context, page, link_rx, expect_rx, what, menu_rx=r"^\s*Internal\s*$"):
    """点左上角 Internal 菜单 → 点链接；打开后检查页面内容，并打印页面网址"""
    rx = re.compile(link_rx, re.I)
    try:
        if page.is_closed():
            page = context.pages[-1]
    except Exception:
        pass

    def find():
        return first_visible(page, [lambda r: r.get_by_role("link", name=rx),
                                    lambda r: r.get_by_text(rx),
                                    lambda r: r.locator("a").filter(has_text=rx)])

    def find_wait(secs=4.0):
        t = 0.0
        while True:
            got = find()
            if got is not None or t >= secs:
                return got
            page.wait_for_timeout(400)
            t += 0.4

    def open_menu():
        scroll_step(page, -5000)         # 菜单按钮在页面最上面；之前滚动过的话先滚回顶部
        page.wait_for_timeout(300)
        menu = first_visible(page, [lambda r: r.get_by_text(re.compile(menu_rx)),
                                    lambda r: r.locator("[aria-label*=menu i], [class*=hamburger i]")])
        if menu is None:
            return False
        click_el(page, menu, wait=900)
        return True

    link = find()
    if link is None:
        if open_menu():
            link = find_wait()
    if link is None:
        print(f"  当前页面没找到「{what}」，先回到 General info 页面，再点 Internal 菜单找一次 …")
        try:
            page = open_page(page, "general_info")
        except Exception as e:
            print(f"  回到 General info 失败：{(str(e).splitlines() or [''])[0][:120]}")
        if open_menu():
            link = find_wait()
        if link is None and open_menu():        # 可能第一次点击把已展开的菜单关掉了，再点一次
            link = find_wait()
    if link is None:
        pause(f"没能自动找到「{what}」：请在浏览器里点左上角 Internal 菜单 → {what}，打开后按 Enter")
        pg = context.pages[-1]
    else:
        pg = click_maybe_popup(context, page, link, wait=2500)
    STATE["page"] = pg
    pg.wait_for_timeout(1000)
    if not has_text(pg, expect_rx):
        pause(f"打开的页面里没看到预期内容（{what}），请手动打开该页面后按 Enter")
        pg = context.pages[-1]
        STATE["page"] = pg
    print(f"  页面网址（可发给维护者做成直达）：{strip_ses(pg.url)}")
    return pg


# ================= 第 4 步：Important Information - Standard Phrases =================
REL_JS = r"""
() => {
  document.querySelectorAll('[data-atour-rel]').forEach(e => e.removeAttribute('data-atour-rel'));
  const rx = /reserves the right to release the room/i;
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_TEXT);
  let lastCb = null, n, state = 0, sels = 0;
  while ((n = w.nextNode())) {
    if (n.nodeType === 1) {
      if (n.tagName === 'INPUT' && n.type === 'checkbox') { if (state === 1) break; lastCb = n; }
      else if (n.tagName === 'SELECT' && state === 1 && sels < 2) { n.setAttribute('data-atour-rel', sels === 0 ? 'h' : 'm'); sels++; }
      continue;
    }
    const p = n.parentElement;
    if (state === 0 && p && !['SCRIPT', 'STYLE', 'OPTION'].includes(p.tagName) && rx.test(n.textContent)) {
      if (!lastCb) return {found: false};
      lastCb.setAttribute('data-atour-rel', 'cb'); state = 1;
    }
  }
  const cb = document.querySelector('[data-atour-rel=cb]'), h = document.querySelector('[data-atour-rel=h]'), m = document.querySelector('[data-atour-rel=m]');
  if (!cb) return {found: false};
  const cur = s => s && s.options[s.selectedIndex] ? s.options[s.selectedIndex].text.trim() : null;
  return {found: true, checked: cb.checked, h: cur(h), m: cur(m), hasH: !!h, hasM: !!m};
}
"""


def rel_state(pg):
    for r_ in roots(pg):
        try:
            st = r_.evaluate(REL_JS)
        except Exception:
            continue
        if st and st.get("found"):
            return r_, st
    return None, None


def choose_option(sel, rx):
    opts = sel.evaluate("s => [...s.options].map(o => o.text.trim())")
    idx = next((i for i, t in enumerate(opts) if re.fullmatch(rx, t)), None)
    if idx is None:
        return False
    sel.select_option(index=idx)
    return True


def standard_phrases(context, page):
    """勾选「This property reserves the right to release the room after」，时间 18:00，点 Save standard phrases"""
    pg = open_via_menu(context, page, r"important information.*standard phrases", r"reserves the right to release the room",
                       "Important Information - Standard Phrases")
    root, st = rel_state(pg)
    if st is None or not st["hasH"] or not st["hasM"]:
        pause("没能识别「release the room after」那一行的勾选框和时间下拉框，请手动：勾选它，时间设为 18:00，点 Save standard phrases")
        return "手动处理"
    print(f"  当前：{'已勾选' if st['checked'] else '未勾选'} ｜ 时间 {st['h']}:{st['m']}")
    REPORT.append(("Standard phrases: release the room after", "已勾选" if st["checked"] else "未勾选", "勾选"))
    REPORT.append(("Standard phrases: release time", f"{st['h']}:{st['m']}", "18:00"))
    if DRY_RUN:
        print("[仅检查] 不修改、不点 Save standard phrases")
        return "已检查"
    cb = root.locator('[data-atour-rel="cb"]').first
    highlight(cb)
    if not st["checked"] and not set_checkbox(cb, True):
        pause("勾选「release the room after」没成功，请手动勾选")
    ok_h = choose_option(root.locator('[data-atour-rel="h"]').first, r"0*18")
    ok_m = choose_option(root.locator('[data-atour-rel="m"]').first, r"0{1,2}")
    if not (ok_h and ok_m):
        pause("时间下拉框里没找到 18 / 00，请手动选成 18:00")
    btn = find_scrolling(pg, [lambda r: r.locator("input[value*='Save standard phrases' i]"),
                              lambda r: r.get_by_role("button", name=re.compile(r"save standard phrases", re.I)),
                              lambda r: r.locator("button, input[type=submit]").filter(has_text=re.compile(r"save standard phrases", re.I))])
    if btn is None:
        pause("没找到 Save standard phrases 按钮，请手动点击")
        return "手动处理"
    highlight(btn)
    print("  点击：Save standard phrases")
    arm_dialog(pg)
    btn.click()
    try:
        pg.wait_for_load_state("domcontentloaded", timeout=15000)
    except Exception:
        pass
    pg.wait_for_timeout(2500)
    _, st2 = rel_state(pg)
    if st2 and st2["checked"] and st2["h"] and st2["h"].lstrip("0") == "18" and (st2["m"] or "").strip("0") == "":
        print(f"  ✔ 保存后读回：已勾选，时间 {st2['h']}:{st2['m']}")
    else:
        note(f"保存后读回的状态是 {st2}，请到后台核对 release the room 是否已勾选且为 18:00")
    return "已完成"


# ================= Children policies =================
def children_policy(context, page):
    """Property policies → Children policies 卡片：要显示 Children of any age are allowed；不是则 Edit → Yes → 保存"""
    ok_rx = r"Children of any age are allowed"
    page = open_page(page, "policies")
    body = ""
    for r_ in roots(page):
        try:
            body += r_.inner_text("body", timeout=3000) + "\n"
        except Exception:
            pass
    m = re.search(r"Child policies\s*(.{0,120})", body, re.S)
    cur = re.sub(r"\s+", " ", m.group(1)).strip() if m else "（没读到）"
    if has_text(page, ok_rx):
        print("  Children policies 已经是：Children of any age are allowed，无需修改")
        REPORT.append(("Children policies", "Children of any age are allowed", "无需修改"))
        return "已检查（无需修改）"
    print(f"  Children policies 当前显示：{cur}")
    REPORT.append(("Children policies", cur[:80], "Yes（Children of any age are allowed）"))
    if DRY_RUN:
        print("[仅检查] 不点 Edit、不修改")
        return "已检查"
    edit = first_visible(page, [lambda r: r.locator("xpath=//*[normalize-space(text())='Children policies']/following::*[(self::button or self::a) and normalize-space(.)='Edit'][1]")])
    if edit is None:
        pause("没找到 Children policies 卡片上的 Edit，请手动点 Edit，选 Yes 并保存")
        return "手动处理"
    click_el(page, edit, wait=2500)
    page.wait_for_load_state("domcontentloaded")
    if not has_text(page, r"Children policies and occupancy|allow children"):
        pause("没有进入 Children policies and occupancy 页面，请手动打开并选 Yes")
    yes = first_visible(page, [lambda r: r.get_by_role("radio", name=re.compile(r"^\s*yes\s*$", re.I)),
                               lambda r: r.get_by_label(re.compile(r"^\s*yes\s*$", re.I)),
                               lambda r: r.locator("label").filter(has_text=re.compile(r"^\s*yes\s*$", re.I))])
    if yes is None:
        pause("没找到 Yes 单选项，请手动点 Yes 左边的蓝色圈并保存")
        return "手动处理"
    highlight(yes)
    if not set_checkbox(yes, True):
        pause("点 Yes 没成功，请手动点击 Yes 左边的圈")
    print("  已选 Yes")
    result = save(page, "Children policies：Do you allow children under 18 → Yes")
    page = open_page(page, "policies")
    if has_text(page, ok_rx):
        print("  ✔ 保存后读回：Children of any age are allowed")
    else:
        note("保存后 Children policies 仍没显示 “Children of any age are allowed”，可能还要设置年龄/价格，请到后台核对")
    return result


# ================= Standard Phrases 之后：Hotel contracts / 营业执照 =================
DOMICILE_JS = r"""
() => {
  const norm = s => (s || '').replace(/\s+/g, ' ').trim();
  const labRx = /^domicile\s*\/\s*business premises$/i;
  const all = [...document.querySelectorAll('body *')].filter(e => e.getClientRects().length && labRx.test(norm(e.innerText)));
  const lab = all.find(e => ![...e.children].some(c => labRx.test(norm(c.innerText))));
  const lines = document.body.innerText.split('\n').map(norm).filter(Boolean);
  const i = lines.findIndex(t => labRx.test(t));
  const near = i >= 0 ? lines.slice(i + 1, i + 4) : [];
  if (!lab) return {found: false, near};
  let a = lab;
  for (let k = 0; k < 6 && a && a !== document.body; k++, a = a.parentElement) {
    const sib = a.nextElementSibling;
    if (sib && norm(sib.innerText)) return {found: true, value: norm(sib.innerText), near};
  }
  return {found: i >= 0, value: '', near};
}
"""

LICENCE = {   # 华住集团营业执照固定模版（汉庭星空）
    "name": "汉庭星空（上海）酒店管理有限公司",
    "legal": "何晖",
    "address": "中国（上海）自由贸易试验区浦东大道2123号3层F33",
    "code": "91310000785850071G",
    "type_rx": r"limited liability company",
    "term_rx": r"long[- ]?term",
    "check_idx": [0, 1, 3],         # 勾选第 1、2、4 个框
}
LICENCE_IMAGE = ""


def find_licence_image():
    here = Path(__file__).resolve().parent
    for d in (Path.cwd(), here, Path.home() / "Downloads", Path.home() / "Desktop", Path.home() / "Documents"):
        for pat in ("汉庭星空营业执照*", "*营业执照*"):
            for f in sorted(d.glob(pat)):
                if f.suffix.lower() in (".png", ".jpg", ".jpeg", ".pdf") and f.is_file():
                    return str(f)
    return ""


FORM_FIELDS_JS = r"""
() => {
  const norm = s => (s || '').replace(/\s+/g, ' ').trim();
  document.querySelectorAll('[data-atour-f]').forEach(e => e.removeAttribute('data-atour-f'));
  const els = [...document.querySelectorAll('input,select,textarea')].filter(e =>
      !['hidden', 'submit', 'button', 'image', 'reset'].includes((e.type || '').toLowerCase()) &&
      (e.getClientRects().length || (e.type || '').toLowerCase() === 'file'));
  return els.map((e, i) => {
    e.setAttribute('data-atour-f', String(i));
    let lab = '';
    if (e.id) { const l = document.querySelector('label[for="' + CSS.escape(e.id) + '"]'); if (l) lab = norm(l.innerText); }
    if (!lab) { const l = e.closest('label'); if (l) lab = norm(l.innerText); }
    if (!lab) lab = norm(e.getAttribute('aria-label') || '');
    if (!lab) { let c = e.parentElement; for (let k = 0; k < 4 && c && !lab; k++, c = c.parentElement) { const t = norm(c.innerText); if (t && t.length < 120) lab = t; } }
    return {i, tag: e.tagName.toLowerCase(), type: (e.type || '').toLowerCase(), name: e.name || '', id: e.id || '',
            label: lab.slice(0, 120), ph: e.placeholder || '', checked: !!e.checked,
            value: e.type === 'file' ? '' : (e.value || '').slice(0, 40),
            opts: e.tagName === 'SELECT' ? [...e.options].map(o => norm(o.text)).slice(0, 40) : null};
  });
}
"""


def map_licence_fields(fields):
    """按标签把表单里的文本框对应到 name / legal / address / code；认不全且正好 4 个文本框时按顺序（名称、法人、住所、代码）"""
    texts = [f for f in fields if f["tag"] in ("input", "textarea") and f["type"] in ("text", "", "textarea", "search")]
    used, plan = set(), {}

    def lab(f):
        return (f["label"] + " " + f["name"] + " " + f["id"] + " " + f["ph"]).lower()

    def take(key, rx, excl=None):
        for f in texts:
            if f["i"] in used:
                continue
            if re.search(rx, lab(f)) and not (excl and re.search(excl, lab(f))):
                plan[key] = f["i"]
                used.add(f["i"])
                return
    take("legal", r"legal|representative|owner|法定|法人")
    take("address", r"domicile|premises|address|住所|地址")
    take("code", r"credit code|registration|licen[cs]e (?:no|number)|unified|uscc|social credit|统一|信用代码|注册号|number|code")
    take("name", r"name|名称", r"legal|representative")
    if len(texts) == 4:
        for pos, k in enumerate(["name", "legal", "address", "code"]):
            if k not in plan and texts[pos]["i"] not in used:
                plan[k] = texts[pos]["i"]
                used.add(texts[pos]["i"])
    return plan


def form_fields(fp):
    best = (None, [])
    for r_ in roots(fp):
        try:
            f = r_.evaluate(FORM_FIELDS_JS)
        except Exception:
            continue
        if len(f) > len(best[1]):
            best = (r_, f)
    return best


def choose_first(root, fields, rx_text, what):
    """下拉框里第一个匹配的选项，或单选项里第一个匹配的标签；返回说明文字，没找到返回 None"""
    rx = re.compile(rx_text, re.I)
    for f in fields:
        if f["tag"] == "select" and f["opts"]:
            idx = next((k for k, t in enumerate(f["opts"]) if rx.search(t)), None)
            if idx is not None:
                el = root.locator(f'[data-atour-f="{f["i"]}"]').first
                if el.evaluate("s => s.selectedIndex") != idx:
                    el.select_option(index=idx)
                return f"{what}：{f['opts'][idx]}"
    for f in fields:
        if f["type"] == "radio" and rx.search(f["label"]):
            el = root.locator(f'[data-atour-f="{f["i"]}"]').first
            if not f["checked"] and not set_checkbox(el, True):
                return None
            return f"{what}：{f['label']}"
    return None


def add_licence(context, page):
    """Property → General info & property status → 往下找 Business licence 的 Add → 按固定模版填写 → Submit（提交前需你确认）"""
    pg = open_via_menu(context, page, r"General info\s*&\s*property status", r"General info|property status|Licen[cs]e",
                       "Property → General info & property status", menu_rx=r"^\s*Property\s*\d*\s*$")
    add = None
    for _ in range(25):                     # 往下拉，找 Business licence 那一行的蓝字 Add
        tag_row(pg, LIC_NAME_RX, ["Add"])
        add = first_visible(pg, [
            lambda r: r.locator("[data-hz='Add']"),
            lambda r: r.locator("tr").filter(has_text=re.compile(r"business licen[cs]e", re.I)).locator("a, button").filter(has_text=re.compile(r"^\s*Add\s*$")),
            lambda r: r.locator("xpath=//*[contains(normalize-space(text()),'Business licence') or contains(normalize-space(text()),'Business license')]/following::a[normalize-space(.)='Add'][1]")])
        if add is not None:
            break
        try:
            pg.mouse.wheel(0, 900)
        except Exception:
            pass
        pg.wait_for_timeout(600)
    if add is None:
        pause("没在页面里找到 Business licence 那一行的蓝字 Add，请手动往下拉并点 Add，打开表单后按 Enter")
        fp = context.pages[-1]
    else:
        highlight(add)
        fp = click_maybe_popup(context, pg, add, wait=3500)
    STATE["page"] = fp
    STATE["step"] = "add_licence_form"
    dump_page(fp)                             # 表单我还没见过：导出页面结构，核对字段时用
    root, fields = form_fields(fp)
    if not fields:
        pause("Add 打开后没有识别到表单字段，请手动填写")
        return "手动处理"
    print("  表单里识别到的字段（标签/类型）：")
    for f in fields:
        print(f"    #{f['i']} {f['tag']}/{f['type']} ｜ {f['label'][:60] or '（无标签）'}" + (f" ｜ 选项：{', '.join(f['opts'][:6])}…" if f.get("opts") else ""))
    plan = map_licence_fields(fields)
    cbs = [f for f in fields if f["type"] == "checkbox"]
    files = [f for f in fields if f["type"] == "file"]
    missing = [k for k in ("name", "legal", "address", "code") if k not in plan]
    print(f"  对应结果：{ {k: '#' + str(v) for k, v in plan.items()} } ｜ 复选框 {len(cbs)} 个 ｜ 上传框 {len(files)} 个")
    for k, lbl in (("name", "名称"), ("legal", "法定代表人"), ("address", "住所"), ("code", "信用代码")):
        REPORT.append((f"营业执照模版：{lbl}", "-", LICENCE[k]))
    REPORT.append(("营业执照模版：复选框", f"共 {len(cbs)} 个", "勾选第 1、2、4 个"))
    REPORT.append(("营业执照模版：Type / 期限", "-", "limited liability company（第一个）/ long term"))
    if DRY_RUN:
        print("[仅检查] 已打开 Add 表单，不填写、不提交")
        return "已检查"
    if missing or len(cbs) < 4:
        pause(f"表单字段没识别全（缺：{missing or '无'}；复选框 {len(cbs)} 个，需要至少 4 个）。请把刚导出的 huazhu_debug 文件发给维护者；"
              "你也可以现在手动补全后按 Enter（脚本接着处理 Type/期限/提交）")
        root, fields = form_fields(fp)
        plan = map_licence_fields(fields)
        cbs = [f for f in fields if f["type"] == "checkbox"]
        files = [f for f in fields if f["type"] == "file"]
    for k in ("name", "legal", "address", "code"):
        if k in plan:
            el = root.locator(f'[data-atour-f="{plan[k]}"]').first
            highlight(el)
            if not fill_verified(el, LICENCE[k]):
                note(f"营业执照「{k}」没填成功，请手动填：{LICENCE[k]}")
    picked = []
    for idx in LICENCE["check_idx"]:
        if idx < len(cbs):
            el = root.locator(f'[data-atour-f="{cbs[idx]["i"]}"]').first
            highlight(el)
            set_checkbox(el, True)
            picked.append(f"第{idx + 1}个：{cbs[idx]['label'][:70] or '（无标签）'}")
    print("  已勾选：" + " ｜ ".join(picked))
    t1 = choose_first(root, fields, LICENCE["type_rx"], "Type")
    t2 = choose_first(root, fields, LICENCE["term_rx"], "期限")
    print(f"  {t1 or 'Type：没找到 limited liability company 选项'} ｜ {t2 or '期限：没找到 long term 选项'}")
    if not t1 or not t2:
        pause("Type 或 期限 没能自动选好，请手动选：Type = limited liability company（第一个），期限 = long term")
    if files:
        if LICENCE_IMAGE:
            try:
                root.locator(f'[data-atour-f="{files[0]["i"]}"]').first.set_input_files(LICENCE_IMAGE)
                print(f"  已上传执照图片：{Path(LICENCE_IMAGE).name}")
                fp.wait_for_timeout(2500)
            except Exception as e:
                pause(f"上传执照图片没成功（{type(e).__name__}），请手动上传 汉庭星空营业执照.png")
        else:
            pause("表单里有上传框，但没找到执照图片（汉庭星空营业执照*.png）。请手动上传，或下次用 --licence-image 指定路径")
    # 提交前确认（Add 表单第一次接入，保险起见）
    print("\n提交前请在浏览器里核对：")
    for k, lbl in (("name", "名称"), ("legal", "法定代表人"), ("address", "住所"), ("code", "信用代码")):
        print(f"  {lbl}：{LICENCE[k]}")
    if not ask("核对无误，点击 Submit 提交营业执照?"):
        return "已跳过（未提交）"
    btn = find_scrolling(fp, [lambda r: r.get_by_role("button", name=re.compile(r"^\s*submit\s*$", re.I)),
                              lambda r: r.locator("input[type=submit][value*=Submit i], button[type=submit]"),
                              lambda r: r.locator("button, a[role=button]").filter(has_text=re.compile(r"^\s*submit\s*$", re.I))])
    if btn is None:
        pause("没找到 Submit 按钮，请手动下拉并点击 Submit")
        return "手动处理"
    highlight(btn)
    print("  点击：Submit")
    arm_dialog(fp)
    btn.click()
    try:
        fp.wait_for_load_state("domcontentloaded", timeout=15000)
    except Exception:
        pass
    fp.wait_for_timeout(3000)
    return "已完成"



HZ_COMMON_JS = r"""
const vis = e => { const r = e.getBoundingClientRect(); if (r.width <= 0 || r.height <= 0) return false;
  const cs = getComputedStyle(e); return cs.visibility !== 'hidden' && cs.display !== 'none'; };
const own = e => [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join(' ').replace(/\s+/g, ' ').trim();
const allEls = () => [...document.querySelectorAll('body *')].filter(e => !['SCRIPT', 'STYLE', 'OPTION', 'NOSCRIPT'].includes(e.tagName) && vis(e));
const wordPoint = (el, word) => {      // 文字合并在一个元素里（如 "View Delete"）时，取其中某个词的坐标
  el.scrollIntoView({block: 'center'});
  const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) {
    const m = new RegExp('(^|\\s)(' + word + ')(?=\\s|$)', 'i').exec(n.textContent);
    if (m) { const st = m.index + m[1].length; const rg = document.createRange(); rg.setStart(n, st); rg.setEnd(n, st + word.length);
      const r = rg.getBoundingClientRect(); return {x: r.left + r.width / 2, y: r.top + r.height / 2}; }
  }
  return null;
};
const bandText = (lo, hi, all) => all.filter(e => { const t = own(e); if (!t) return false; const r = e.getBoundingClientRect(); const cy = (r.top + r.bottom) / 2; return cy >= lo && cy <= hi; })
  .sort((a, b) => a.getBoundingClientRect().left - b.getBoundingClientRect().left);
"""

HZROW_JS = "(a) => {" + HZ_COMMON_JS + r"""
  document.querySelectorAll('[data-hz]').forEach(e => e.removeAttribute('data-hz'));
  const all = allEls(); const nrx = new RegExp(a.nameRx, 'i');
  const nameEl = all.find(e => { const t = own(e); return t && t.length < 60 && nrx.test(t); });
  if (!nameEl) return {found: false};
  const nr = nameEl.getBoundingClientRect();
  const band = bandText(nr.top - 18, nr.bottom + 18, all);
  const out = {found: true, rowText: band.map(own).join(' | '), labels: {}};
  for (const lb of a.labels) {
    const el = band.find(e => own(e).toLowerCase() === lb.toLowerCase());
    if (el) { el.setAttribute('data-hz', lb); out.labels[lb] = 'exact'; continue; }
    const w = band.find(e => own(e).length < 40 && new RegExp('(^|\\s)' + lb + '(\\s|$)', 'i').test(own(e)));
    if (w) { const pt = wordPoint(w, lb); if (pt) out.labels[lb] = pt; }
  }
  return out;
}"""

OPT_JS = "() => {" + HZ_COMMON_JS + r"""
  document.querySelectorAll('[data-hz-opt]').forEach(e => e.removeAttribute('data-hz-opt'));
  const all = allEls();
  const h = all.find(e => { const t = own(e); return t && t.length < 60 && /^optional licen[cs]e/i.test(t); });
  if (!h) return {found: false};
  const hb = h.getBoundingClientRect().bottom;
  const items = [];
  const dels = all.filter(e => e.getBoundingClientRect().top >= hb - 2 && own(e).length < 40 && /(^|\s)delete(\s|$)/i.test(own(e)))
    .sort((a, b) => a.getBoundingClientRect().top - b.getBoundingClientRect().top);
  for (const d of dels) {
    const r = d.getBoundingClientRect();
    const text = bandText(r.top - 18, r.bottom + 18, all).map(own).join(' | ').slice(0, 200);
    if (own(d).toLowerCase() === 'delete') { d.setAttribute('data-hz-opt', String(items.length)); items.push({text, mode: 'exact'}); }
    else { const pt = wordPoint(d, 'delete'); if (pt) items.push({text, mode: 'coord', x: pt.x, y: pt.y}); }
  }
  return {found: true, items};
}"""


class CoordLink:
    """文字合并在一起（如 "View Delete"）时，按词的坐标点击"""
    def __init__(self, page, x, y):
        self.page, self.x, self.y = page, x, y

    def click(self, **kw):
        self.page.mouse.click(self.x, self.y)

    def scroll_into_view_if_needed(self, **kw):
        pass

    def evaluate(self, *a, **kw):
        return None

    def inner_text(self, **kw):
        return "（按坐标点击）"


def _page_of(root):
    return root.page if hasattr(root, "page") and not callable(root.page) else getattr(root, "page", root)


def tag_row(pg, name_rx, labels):
    for r_ in roots(pg):
        try:
            x = r_.evaluate(HZROW_JS, {"nameRx": name_rx, "labels": labels})
        except Exception:
            continue
        if x and x.get("found"):
            return r_, x
    return None, None


def optional_items(pg):
    """Optional Licence(s) 下的文件（以 Delete 为准）。没有 Optional 区块返回 None"""
    for r_ in roots(pg):
        try:
            x = r_.evaluate(OPT_JS)
        except Exception:
            continue
        if x and x.get("found"):
            return r_, x["items"]
    return None, None


HC_EXPECT = r"Licen[cs]es? of the Property Owner|Required Licen"
LIC_ROW_RX = re.compile(r"business licen[cs]e", re.I)


def open_contracts(context, page):
    return open_via_menu(context, page, r"^\s*Hotel contracts\s*$", HC_EXPECT, "Hotel contracts")


LIC_NAME_RX = r"^business licen[cs]e\W*$"


def row_text(pg):
    root, x = tag_row(pg, LIC_NAME_RX, ["View", "Delete"])
    if x:
        return re.sub(r"\s+", " ", x.get("rowText", "")).strip()
    row = first_visible(pg, [lambda r: r.locator("tr").filter(has_text=LIC_ROW_RX)])
    try:
        return re.sub(r"\s+", " ", row.inner_text()).strip() if row is not None else ""
    except Exception:
        return ""


def row_link(pg, label):
    """Business licence 那一行里的 View / Delete（按同一视觉行定位，不依赖 tr / a 标签）"""
    root, x = tag_row(pg, LIC_NAME_RX, ["View", "Delete"])
    if x:
        info = x.get("labels", {}).get(label)
        if info == "exact":
            return first_visible(pg, [lambda r: r.locator(f"[data-hz='{label}']")])
        if isinstance(info, dict):
            return CoordLink(pg, info["x"], info["y"])
        return None             # 找到了 Business licence 这一行，但行里没有该链接（比如 N/A）
    rx = re.compile(rf"^\s*{label}\s*$", re.I)      # 没认出行：退回旧的按标签查找
    got = first_visible(pg, [lambda r: r.locator("tr").filter(has_text=LIC_ROW_RX)
                             .locator("a, button, span, input[type=button], input[type=submit]").filter(has_text=rx)])
    if got is not None:
        return got
    return first_visible(pg, [lambda r: r.locator(
        "xpath=//*[contains(normalize-space(text()),'Business licence') or contains(normalize-space(text()),'Business license')]"
        f"/following::*[self::a or self::button or self::span][normalize-space(.)='{label}'][1]")])


def clean_optional_licences(context, page, pg):
    """v3.21：Optional Licence(s) 下如果有其他文件，只列出来并提醒，不再自动删除，留给人工处理"""
    root, items = optional_items(pg)
    if items is None:
        print("  没找到 Optional Licence(s) 区块，跳过")
        return pg
    if not items:
        print("  Optional Licence(s) 下没有文件，不用处理")
        return pg
    print(f"  Optional Licence(s) 下有 {len(items)} 个其他文件（脚本不删除，请人工处理）：")
    for i, it in enumerate(items, 1):
        print(f"    {i}. {it['text'] or '（没读到文字）'}")
    REPORT.append(("Optional Licence(s)", f"{len(items)} 个文件", "不删除，人工处理"))
    note(f"Optional Licence(s) 下还有 {len(items)} 个其他文件，脚本没有删除，请人工检查处理")
    return pg


def open_licence_view(context, pg):
    """Business licence 点 View。返回 (状态, View 页面, 该行文字)；状态 ok / na / manual"""
    rt = row_text(pg)
    view = row_link(pg, "View")
    if view is None:
        if re.search(r"N/A", rt) or (not rt and has_text(pg, r"^\s*N/A\s*$")):
            return "na", None, rt
        pause("没找到 Business licence 那一行的 View，请手动点击 View，打开后按 Enter")
        vp = context.pages[-1]
    else:
        vp = click_maybe_popup(context, pg, view, wait=3000)
    STATE["page"] = vp
    vp.wait_for_timeout(1500)
    return "ok", vp, rt


def read_premises(vp):
    """在 View 页读 Domicile/Business premises。返回 (内容 或 None, 页面是否出现华住模版公司名)"""
    res = None
    for _ in range(8):
        for r_ in roots(vp):
            try:
                x = r_.evaluate(DOMICILE_JS)
            except Exception:
                continue
            if x and x.get("found"):
                res = x
                break
        if res and (res.get("value") or res.get("near")):
            break
        vp.wait_for_timeout(1000)
    body = ""
    for r_ in roots(vp):
        try:
            body += " " + r_.locator("body").inner_text(timeout=3000)
        except Exception:
            pass
    norm = lambda t: re.sub(r"\s+", "", unicodedata.normalize("NFKC", str(t or "")))
    own_name = norm(LICENCE["name"]) in norm(body)
    if not res:
        return None, own_name
    value = res.get("value") or " ".join(res.get("near", [])[:2])
    print("\n" + "=" * 60)
    print(f"营业执照 Domicile/Business premises：{value}")
    print("=" * 60 + "\n")
    return value, own_name


def close_view(vp, pg):
    try:
        if vp is not None and vp is not pg and not vp.is_closed():
            vp.close()
        pg.bring_to_front()
        STATE["page"] = pg
    except Exception:
        pass


def _core_addr(a):
    t = clean_address(a)
    return re.sub(r"[\s,，.。;；:：()（）]", "", unicodedata.normalize("NFKC", t or ""))


_CN_NUM = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9, "十": 10}


def _num(x):
    x = str(x)
    if x.isdigit():
        return int(x)
    if x == "十":
        return 10
    if len(x) == 2 and x[0] == "十":
        return 10 + _CN_NUM.get(x[1], 0)
    if len(x) == 2 and x[1] == "十":
        return _CN_NUM.get(x[0], 0) * 10
    return _CN_NUM.get(x)


def _addr_parts(t):
    """道路、门牌号、栋、单元、房间号（7楼一号 → 701；701 → 701）"""
    m = re.match(r"(.+?)(\d+(?:-\d+)?)号", t)
    road, no = (m.group(1), m.group(2)) if m else (None, None)
    rest = t[m.end():] if m else t
    dong = re.search(r"(\d+)栋", rest)
    unit = re.search(r"(\d+)单元", rest)
    room = None
    fl = re.search(r"([0-9]+|[一二三四五六七八九十]+)[楼层]\s*([0-9]+|[一二三四五六七八九十]+)?\s*号?", rest)
    if fl and _num(fl.group(1)):
        f_ = _num(fl.group(1))
        r_ = _num(fl.group(2)) if fl.group(2) else None
        room = f"{f_}{r_:02d}" if r_ else str(f_)
    else:
        rm = re.search(r"单元(\d{3,4})(?!\d)", rest) or re.search(r"(?<![\d-])(\d{3,4})(?:室|房|号)?$", rest)
        if rm:
            room = rm.group(1)
    return road, no, (dong.group(1) if dong else None), (unit.group(1) if unit else None), room


def addr_same(a, b):
    """两个中文地址是否是同一处（去省市区后比对道路 + 门牌号 + 栋/单元/房号）。True / False / None（无法判断）"""
    ca, cb = _core_addr(a), _core_addr(b)
    if not ca or not cb:
        return None
    if ca == cb or ca in cb or cb in ca:
        return True
    ra, na, da, ua, rma = _addr_parts(ca)
    rb, nb, db, ub, rmb = _addr_parts(cb)
    if na and nb:
        if na != nb:
            return False
        # 道路名允许少/错一个字（草金南路南段 vs 草金路南段）
        import difflib
        if not (ra in rb or rb in ra or difflib.SequenceMatcher(None, ra, rb).ratio() >= 0.8):
            return False
        for x, y in ((da, db), (ua, ub), (rma, rmb)):    # 两边都写了才比；不一样就是不一致
            if x and y and x != y:
                return False
        return True
    return False


def dialog_confirm(page, rx):
    """点击页面上弹出的二次确认弹窗里的按钮（只在 dialog/modal 内找，避免误点页面本身的按钮）"""
    page.wait_for_timeout(1200)
    conf = first_visible(page, [lambda r: r.locator("[role=dialog], [role=alertdialog], [aria-modal=true], .modal.show, .modal.in")
                                .locator("button, input[type=button], input[type=submit], a[role=button]").filter(has_text=re.compile(rx, re.I))])
    if conf is not None:
        highlight(conf)
        try:
            print("  点击确认弹窗：" + ((conf.inner_text() or conf.get_attribute("value") or "").strip()[:30]))
        except Exception:
            pass
        conf.click()
        page.wait_for_timeout(2000)
        return True
    return False


def approve_licence(vp):
    """在 View 打开的执照页点 Approve（按钮在页面下方，会向下滚动寻找）"""
    btn = find_scrolling(vp, [
        lambda r: r.get_by_role("button", name=re.compile(r"^\s*Approve\b", re.I)),
        lambda r: r.locator("input[type=submit][value*=Approve i], input[type=button][value*=Approve i]"),
        lambda r: r.locator("button, a, a[role=button]").filter(has_text=re.compile(r"^\s*Approve\s*$", re.I)),
        lambda r: r.get_by_text(re.compile(r"^\s*Approve\s*$"))])
    if btn is None:
        if has_text(vp, r"\bApproved\b"):
            print("  页面显示已经是 Approved，不用再点")
            return "已是 Approved"
        pause("没找到 Approve 按钮，请手动点击 Approve")
        return "手动处理"
    if DRY_RUN:
        print("[仅检查] 找到 Approve 按钮，正式运行时会点击它")
        return "已检查"
    highlight(btn)
    print("  点击：Approve")
    arm_dialog(vp)
    btn.click()
    vp.wait_for_timeout(1500)
    dialog_confirm(vp, r"^\s*(confirm|yes|ok|approve|submit|save)\s*$")
    try:
        vp.wait_for_load_state("domcontentloaded", timeout=10000)
    except Exception:
        pass
    vp.wait_for_timeout(1500)
    return "已完成"


def verify_licence_status(context, page, want=r"approved"):
    """回 Hotel contracts 读 Business licence 那一行，核对状态"""
    pg = open_contracts(context, page)
    rt = row_text(pg)
    print(f"  Hotel contracts 里 Business licence 这一行：{rt[:200] or '（没读到）'}")
    if re.search(want, rt, re.I):
        print("  ✔ 状态核对通过")
        return pg, True
    note(f"回到 Hotel contracts 没看到「{want}」状态（行内容：{rt[:120]}），请核对")
    return pg, False


def delete_licence(context, page, pg):
    """Hotel contracts 里 Business licence 点 Delete（调用前已经让用户确认过）。成功返回 True"""
    link = row_link(pg, "Delete")
    if link is None:
        pause("没找到 Business licence 那一行的 Delete，请手动删除原有执照，删除完成后按 Enter")
        return True
    highlight(link)
    print("  点击：Delete")
    arm_dialog(pg)
    link.click()
    dialog_confirm(pg, r"^\s*(delete|confirm|yes|ok|remove)\s*$")
    try:
        pg.wait_for_load_state("domcontentloaded", timeout=10000)
    except Exception:
        pass
    pg.wait_for_timeout(1500)
    pg = open_contracts(context, page)
    rt = row_text(pg)
    print(f"  删除后 Business licence 这一行：{rt[:200] or '（没读到）'}")
    if row_link(pg, "View") is None or re.search(r"N/A", rt):
        print("  ✔ 原有执照已删除")
        return True
    note(f"点了 Delete，但 Business licence 这一行仍有 View（{rt[:120]}），请核对是否真的删除")
    return False


def add_then_approve(context, page):
    """上传华住集团执照 → 回 Hotel contracts → View → Approve（自己上传的执照，不再核对地址）"""
    try:
        page.bring_to_front()
    except Exception:
        pass
    r = add_licence(context, page)
    if DRY_RUN:
        print("[仅检查] 正式运行时：上传华住集团执照 → 回 Hotel contracts → View → Approve")
        return r
    if r != "已完成":
        return r
    pg = open_contracts(context, page)
    status, vp, _ = open_licence_view(context, pg)
    if status != "ok":
        note("上传后没有在 Hotel contracts 里找到 View（可能还在处理），请稍后手动 View → Approve")
        return "已上传，未 approve"
    value, _own = read_premises(vp)
    if value:
        REPORT.append(("上传后 Domicile/Business premises", "-", value))
        CONFIG["licence_premises"] = value
    ar = approve_licence(vp)
    close_view(vp, pg)
    if ar in ("已完成", "已是 Approved"):
        verify_licence_status(context, page)
    REPORT.append(("华住集团执照 Approve", "-", ar))
    return "已上传并 " + ("approve" if ar in ("已完成", "已是 Approved") else ar)


def premises_unclear(value):
    """读出的住所明显不完整/乱码 → 视为原执照字迹不清"""
    v = re.sub(r"\s+", "", str(value or ""))
    return (len(v) < 6 or not re.search(CJK, v) or "\ufffd" in v
            or bool(re.search(r"[?？]{2,}|[□■]", v)))


def licence_premises(context, page):
    pg = open_contracts(context, page)
    pg = clean_optional_licences(context, page, pg)
    status, vp, rt = open_licence_view(context, pg)
    if status == "na":
        print("  Business licence 的 Details 是 N/A（还没有执照）→ 上传华住集团执照，再 View → Approve")
        REPORT.append(("Business licence", "N/A（没有执照）", "上传华住集团执照 → Approve"))
        return add_then_approve(context, page)
    value, own = read_premises(vp)
    unclear = False
    if value is None:
        if not AUTO_RUN:
            close_view(vp, pg)
            pause("没有在页面上找到 Domicile/Business premises，请手动查看并把内容告诉维护者")
            return "手动处理"
        unclear = True      # 读不到住所 = 原执照字迹/内容无法辨认
        print("  没读到执照上的 Domicile/Business premises（原执照字迹不清或无法辨认）→ 按规则删除并上传华住集团执照")
    else:
        CONFIG["licence_premises"] = value
        REPORT.append(("营业执照 Domicile/Business premises", "-", value))
        if AUTO_RUN and not own and premises_unclear(value):
            unclear = True
            print(f"  执照住所读出来是「{value}」，不完整/有乱码（原执照字迹不清）→ 按规则删除并上传华住集团执照")
    already = bool(re.search(r"\bapproved\b", rt, re.I)) and not re.search(r"pending|waiting|review", rt, re.I)

    # ---- 判断：保留原执照（地址一致 / 本来就是华住集团执照）还是删除换成集团执照
    if unclear:
        same, why = False, "原执照字迹不清/读不出住所"
    elif own or clean_cell(value) == clean_cell(LICENCE["address"]):
        same, why = True, "原有执照就是华住集团执照"
    else:
        gi = CONFIG.get("gi_address") or ""
        if not re.search(CJK, gi):
            print("  General info 里现在的地址已不是中文（可能已改成英文），无法自动比对。")
            flush_stdin()
            gi = input("  请粘贴 General info 的中文地址（直接回车 = 让我问你是否一致）：").strip()
        same = addr_same(value, gi) if gi else None
        print(f"  General info 地址：{gi or '（未提供）'}")
        print(f"  营业执照住所    ：{value}")
        if same is None:
            same = ask("无法自动判断，这两个地址是同一处吗（一致?）", manual=True)
        why = "地址一致" if same else "地址不一致"
        print(f"  比对结果：{why}")

    if same:
        REPORT.append(("原有营业执照", f"{why}，保留", "直接 Approve"))
        if already:
            print("  这张执照已经是 Approved，不用再点")
            close_view(vp, pg)
            return f"已完成（{why}，原执照已是 Approved）"
        ar = approve_licence(vp)
        close_view(vp, pg)
        if ar == "已完成":
            verify_licence_status(context, page)
        REPORT.append(("原有执照 Approve", "-", ar))
        return f"{why}，保留原执照；Approve：{ar}"

    # ---- 地址不一致：删除原执照 → 上传华住集团执照 → Approve
    REPORT.append(("原有营业执照", why, "Delete → 上传华住集团执照 → Approve"))
    close_view(vp, pg)
    if DRY_RUN:
        print("[仅检查] 正式运行时：Delete 原有执照（会先让你确认）→ 上传华住集团执照 → View → Approve")
        add_licence(context, page)       # 试运行只打开 Add 表单看一眼，不填写不提交
        return "已检查"
    if not ask(f"原有营业执照（{why}）。确认【删除】原有执照，再上传华住集团执照并 Approve?"):
        return "已跳过（未删除原有执照）"
    pg = open_contracts(context, page)
    if not delete_licence(context, page, pg):
        return "删除未成功，已停止"
    return add_then_approve(context, page)



# ================= 第 7 步：Internal → Finance → Invoicing details =================
INVOICE_JS = r"""
() => {
  document.querySelectorAll('[data-hz-inv]').forEach(e => e.removeAttribute('data-hz-inv'));
  const vis = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  const norm = s => (s || '').replace(/\s+/g, ' ').trim();
  const own = e => norm([...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join(' '));
  const lab = [...document.querySelectorAll('body *')].find(e => vis(e) && /^company name for invoicing/i.test(own(e)));
  if (!lab) return {found: false};
  let box = lab;
  for (let k = 0; k < 8 && box.parentElement; k++) {
    box = box.parentElement;
    if (box.querySelectorAll('input[type=radio]').length >= 2) break;
  }
  const radios = [...box.querySelectorAll('input[type=radio]')];
  if (radios.length < 2) return {found: false};
  const textOf = r => {
    let t = '';
    if (r.id) { const l = document.querySelector('label[for="' + r.id.replace(/"/g, '\\"') + '"]'); if (l) t = norm(l.innerText); }
    if (!t) { const l = r.closest('label'); if (l) t = norm(l.innerText); }
    if (!t) { let n = r.nextSibling; while (n && !t) { t = norm(n.textContent); n = n.nextSibling; } }
    if (!t && r.parentElement) t = norm(r.parentElement.innerText);
    return t;
  };
  const options = radios.map((r, i) => { r.setAttribute('data-hz-inv', 'r' + i); return {text: textOf(r), checked: r.checked}; });
  const otherIdx = options.findIndex(o => /^other\b/i.test(o.text));
  const tb = [...box.querySelectorAll('input[type=text], input:not([type]), textarea')].find(vis);
  if (tb) tb.setAttribute('data-hz-inv', 'text');
  return {found: true, options, otherIdx, hasText: !!tb, textVal: tb ? tb.value : ''};
}
"""


def read_invoicing(pg):
    for r_ in roots(pg):
        try:
            x = r_.evaluate(INVOICE_JS)
        except Exception:
            continue
        if x and x.get("found"):
            return r_, x
    return None, None


def _nm(t):
    return re.sub(r"[\s()（）]", "", unicodedata.normalize("NFKC", str(t or ""))).lower()


def invoice_matches(x, want):
    """当前选中的是不是 want：选中非 Other 的公司名 == want，或选中 Other 且输入框 == want"""
    for i, o in enumerate(x["options"]):
        if o["checked"]:
            if i == x["otherIdx"]:
                return _nm(x["textVal"]) == _nm(want)
            return _nm(o["text"]) == _nm(want)
    return False


def current_invoice_name(x):
    for i, o in enumerate(x["options"]):
        if o["checked"]:
            return x["textVal"] if i == x["otherIdx"] else o["text"]
    return "（没有选中项）"


def _province_cores():
    out = []
    for region, provs in POSTAL_DATA.items():
        for prov in provs:
            out.append(prov)
            out.append(re.sub(r"(省|自治区|特别行政区|壮族|回族|维吾尔)+", "", prov))
    return sorted({x for x in out if len(x) >= 2}, key=len, reverse=True)


COUNTY_CITIES = ("昆山 常熟 张家港 太仓 江阴 宜兴 义乌 慈溪 余姚 温岭 诸暨 晋江 石狮 福清 海宁 桐乡 乐清 瑞安 嵊州 东阳 永康 丹阳 溧阳 启东 如皋 海门 靖江 "
                 "新沂 邳州 仪征 句容 扬中 兴化 泰兴 胶州 即墨 平度 莱西 龙口 莱州 招远 荣成 寿光 青州 诸城 滕州 曲阜 邹城 新郑 巩义 荥阳 登封 新密 永城 济源 仙桃 潜江 "
                 "天门 大冶 宜都 当阳 老河口 应城 安陆 汉川 麻城 浏阳 醴陵 耒阳 资兴 开平 恩平 台山 四会 罗定 兴宁 雷州 廉江 普宁 陆丰 乐昌 南雄 英德 北流 桂平 都江堰 彭州 "
                 "邛崃 崇州 简阳 江油 广汉 西昌 安宁 宣威 腾冲 个旧 开远 韩城 华阴 兴平 阿拉尔 石河子 五家渠 昌吉 哈密 库尔勒").split()


def _city_fallback(t):
    """表里没有的城市（县级市等）：认「XX市 / XX县」，或常见县级市名；有地名就取地名"""
    t = re.sub(r"^中国|^中华人民共和国", "", t)
    for pc in _province_cores():
        if t.startswith(pc) and len(t) > len(pc):
            t = t[len(pc):].lstrip("省市")
            break
    m = re.match(r"^([\u4e00-\u9fff]{2,4}?)(?:市|县)", t)
    if m and not re.search(r"有限|公司|酒店|管理|投资|发展", m.group(1)):
        return m.group(1)
    for c in sorted(COUNTY_CITIES, key=len, reverse=True):
        if t.startswith(c):
            return c
    m = re.search(r"([\u4e00-\u9fff]{2,4}?)市", t[:14])
    if m and not re.search(r"有限|公司|酒店|管理|投资|发展|集团", m.group(1)):
        return m.group(1)
    for c in sorted(COUNTY_CITIES, key=len, reverse=True):
        if c in t[:10]:
            return c
    return ""


def city_from_company(title):
    """按发票抬头（公司名）读取城市（不带「市」）：上海嘉际酒店管理有限公司 → 上海；浙江省杭州某某公司 → 杭州。
    先看开头（去掉省份后），再看全文；读不到返回空"""
    t = re.sub(r"\s+", "", unicodedata.normalize("NFKC", title or ""))
    t = re.sub(r"^中国|^中华人民共和国", "", t)
    names = {"北京", "天津", "上海", "重庆"}
    for region, provs in POSTAL_DATA.items():
        for prov, v in provs.items():
            for c in (v.get("cities") or {}):
                if c.endswith("市") and len(c) >= 3:
                    names.add(c[:-1])
    ordered = sorted(names, key=len, reverse=True)
    cand = []
    for pc in _province_cores():
        if t.startswith(pc) and len(t) > len(pc):
            cand.append(t[len(pc):].lstrip("省市"))      # 先试「去掉省份」后的开头：吉林省长春… → 长春
            break
    cand.append(t)
    for c_ in cand:
        for n in ordered:
            if c_.startswith(n):
                return n
    best = None
    for n in ordered:
        i = t.find(n)
        if i >= 0 and (best is None or i < best[0]):
            best = (i, n)
    if best:
        return best[1]
    return _city_fallback(t)


def fill_legal_city(pg, want_title):
    """Invoicing details 的 Legal City：按发票抬头里的城市填入（已有且不同不覆盖，只提醒）。返回 是否改动了"""
    city = city_from_company(want_title) or re.sub(r"市$", "", city_from_address(CONFIG.get("address") or ""))
    box = table_field(pg, "Legal City") or field(pg, [r"legal city"])
    if box is None:
        note("Invoicing details 里没找到 Legal City 输入框" + (f"，请手动填：{city}" if city else ""))
        return False
    try:
        cur = box.input_value().strip()
    except Exception:
        cur = ""
    if not city and not cur and not DRY_RUN:
        flush_stdin()
        city = input(f"\n发票抬头「{want_title}」里读不出城市。请输入 Legal City（地名，不带「市」，如 昆山），回车确认：").strip()
    if not city:
        note(f"发票抬头「{want_title}」里读不出城市，Legal City 现在是「{cur or '空'}」，请手动填写")
        REPORT.append(("Legal City", cur or "空", "读不出城市，手动"))
        return False
    REPORT.append(("Legal City", cur or "空", city))
    print(f"  Legal City：现在「{cur or '空'}」 → 抬头里的城市「{city}」")
    if cur == city:
        print("  ✔ Legal City 已经是该城市")
        return False
    if cur:
        note(f"Legal City 已有「{cur}」，和抬头里读到的城市「{city}」不同；没有覆盖，请核对")
        return False
    if DRY_RUN:
        print(f"[仅检查] 正式运行时：Legal City 填 {city}")
        return False
    highlight(box)
    if not fill_verified(box, city):
        note(f"Legal City 没填成功，请手动填：{city}")
        return False
    return True


def invoicing_details(context, page):
    want = (CONFIG.get("invoice_title") or "").strip()
    if not want:
        note("没有读到发票抬头，跳过 Invoicing details")
        return "已跳过"
    pg = open_via_menu(context, page, r"^\s*Invoicing details\s*$", r"Company name for invoicing", "Internal → Finance → Invoicing details")
    root, x = read_invoicing(pg)
    if x is None:
        pause("没能识别 Company name for invoicing 的单选项，请手动核对：选 Other 并填发票抬头，再点 Save")
        return "手动处理"
    print("  Company name for invoicing 的选项：" + " ｜ ".join(("●" if o["checked"] else "○") + o["text"][:40] for o in x["options"]))
    cur = current_invoice_name(x)
    print(f"  当前选中：{cur}；你给的发票抬头：{want}")
    if invoice_matches(x, want):
        print("  ✔ 抬头一致，无需改抬头")
        REPORT.append(("Company name for invoicing", cur, "一致，无需修改"))
        changed = fill_legal_city(pg, want)
        if not changed:
            return "已检查（抬头一致；Legal City 无需改动）"
        res = save(pg, f"Invoicing details：Legal City = {city_from_company(want)}", near=table_field(pg, "Legal City") or field(pg, [r"legal city"]))
        return res
    REPORT.append(("Company name for invoicing", cur, f"选 Other 并填「{want}」"))
    if x["otherIdx"] < 0 or not x["hasText"]:
        pause("没找到 Other 单选项或它下面的输入框，请手动选 Other、填发票抬头并 Save")
        return "手动处理"
    if DRY_RUN:
        print("[仅检查] 不一致：正式运行时会点 Other、填发票抬头、填 Legal City、向下滚动点 Save")
        fill_legal_city(pg, want)
        return "已检查"
    other = first_visible(pg, [lambda r: r.locator(f"[data-hz-inv='r{x['otherIdx']}']")])
    box = first_visible(pg, [lambda r: r.locator("[data-hz-inv='text']")])
    if other is None or box is None:
        pause("没点到 Other 或输入框，请手动选 Other、填发票抬头并 Save")
        return "手动处理"
    highlight(other)
    if not set_checkbox(other, True):
        pause("点 Other 没成功，请手动点 Other 左边的圈")
    highlight(box)
    if not fill_verified(box, want):
        note(f"发票抬头没填成功，请手动填：{want}")
    fill_legal_city(pg, want)
    res = save(pg, f"Invoicing details：Company name for invoicing → Other：{want}", near=box)
    try:
        for r2 in roots(pg):
            msgs = r2.evaluate("() => [...document.querySelectorAll('[role=alert],[class*=error i],[class*=invalid i],[class*=success i],[class*=warning i]')]"
                               ".filter(e => e.offsetParent && e.innerText.trim()).map(e => e.innerText.trim().replace(/\\s+/g, ' ').slice(0, 160)).slice(0, 4)")
            for m_ in dict.fromkeys(msgs):
                print(f"  保存后页面提示：{m_}")
    except Exception:
        pass
    pg = open_via_menu(context, page, r"^\s*Invoicing details\s*$", r"Company name for invoicing", "Internal → Finance → Invoicing details")
    root, x2 = read_invoicing(pg)
    if x2 and invoice_matches(x2, want):
        print(f"  ✔ 保存后读回：{current_invoice_name(x2)}")
    else:
        if x2:
            print("  读回的选项：" + " ｜ ".join(("●" if o["checked"] else "○") + o["text"][:40] for o in x2["options"]))
        note(f"保存后读回的 Company name for invoicing 不是「{want}」（读到：{current_invoice_name(x2) if x2 else '没读到'}）；"
             "可能是 Legal City 等必填项为空导致没保存成功，请看上面「保存后页面提示」并到后台核对")
    return res



# ================= 第 8 步：Rates & Availability → Rate plans（只保留 BNRNBF / BNRBF2） =================
RP_LIST_JS = "() => {" + HZ_COMMON_JS + r"""
  const norm = s => (s || '').replace(/\s+/g, ' ').trim();
  document.querySelectorAll('[data-hz-rp-id]').forEach(e => e.removeAttribute('data-hz-rp-id'));
  const all = allEls();
  const ids = all.filter(e => /^ID\s*\d{5,}$/i.test(own(e))).sort((x, y) => x.getBoundingClientRect().top - y.getBoundingClientRect().top);
  if (!ids.length) return {found: false};
  const plans = ids.map(idEl => {
    const id = own(idEl).replace(/\D/g, '');
    let row = idEl;
    while (row.parentElement && row.parentElement !== document.body) {
      if (ids.filter(o => row.parentElement.contains(o)).length > 1) break;
      row = row.parentElement;
    }
    const lines = (row.innerText || '').split('\n').map(norm).filter(Boolean);
    const k = lines.findIndex(t => /^ID\s*\d{5,}$/i.test(t));
    idEl.setAttribute('data-hz-rp-id', id);
    return {id, name: lines.slice(Math.max(0, k - 2), Math.max(k, 0)).join(' '), text: lines.join(' | ').slice(0, 400)};
  });
  return {found: true, plans};
}"""

RP_ACT_JS = "(a) => {" + HZ_COMMON_JS + r"""
  const norm = s => (s || '').replace(/\s+/g, ' ').trim();
  document.querySelectorAll('[data-hz-rp-act]').forEach(e => e.removeAttribute('data-hz-rp-act'));
  const all = allEls();
  const ids = all.filter(e => /^ID\s*\d{5,}$/i.test(own(e))).sort((x, y) => x.getBoundingClientRect().top - y.getBoundingClientRect().top);
  const k = ids.findIndex(e => own(e).replace(/\D/g, '') === a.id);
  if (k < 0) return {found: false};
  ids[k].scrollIntoView({block: 'center'});
  const me = ids[k].getBoundingClientRect();
  const lim = k + 1 < ids.length ? ids[k + 1].getBoundingClientRect().top - 45 : Infinity;
  const btns = all.filter(e => e.tagName === 'BUTTON' || e.getAttribute('role') === 'button' || (e.tagName === 'INPUT' && /button|submit/.test(e.type)) || e.tagName === 'A');
  const txt = e => norm(e.innerText || e.value || '');
  const del = btns.find(e => { const r = e.getBoundingClientRect(); return /^delete$/i.test(txt(e)) && r.top >= me.top - 5 && r.top < lim; });
  if (del) del.setAttribute('data-hz-rp-act', 'delete');
  const near = btns.filter(e => { const r = e.getBoundingClientRect(); const cy = (r.top + r.bottom) / 2;
    return !txt(e) && cy >= me.top - 70 && cy <= me.bottom + 10 && r.right <= me.left + 4; })
    .sort((x, y) => (y.hasAttribute('aria-expanded') ? 1 : 0) - (x.hasAttribute('aria-expanded') ? 1 : 0));
  if (near.length) near[0].setAttribute('data-hz-rp-act', 'chev');
  return {found: true, hasDel: !!del, hasChev: near.length > 0};
}"""


def read_rate_plans(pg, wait_s=10):
    t = 0
    while True:
        for r_ in roots(pg):
            try:
                x = r_.evaluate(RP_LIST_JS)
            except Exception:
                continue
            if x and x.get("found"):
                return x["plans"]
        if t >= wait_s:
            return None
        pg.wait_for_timeout(500)
        t += 0.5


def rp_tag_actions(pg, pid):
    for r_ in roots(pg):
        try:
            x = r_.evaluate(RP_ACT_JS, {"id": pid})
        except Exception:
            continue
        if x and x.get("found"):
            return x
    return None


def _cmp(t):
    return re.sub(r"[\W_]+", "", str(t or "").lower())


def rp_depends_on(keep_plans, target):
    """保留的价格计划是不是从要删的这个计划派生（如 “10% cheaper than Standard Rate”）"""
    if not target["name"]:
        return False
    needle = "cheaperthan" + _cmp(target["name"])
    return any(needle in _cmp(k["text"]) for k in keep_plans)


def rp_reload_read(pg):
    try:
        pg.reload()
        pg.wait_for_load_state("domcontentloaded")
    except Exception:
        pass
    pg.wait_for_timeout(2000)
    return read_rate_plans(pg) or []


def rp_confirm_delete(pg):
    if dialog_confirm(pg, r"^\s*(delete|confirm|yes|remove|ok)\s*$"):
        return True
    btn = first_visible(pg, [lambda r: r.locator("[class*=modal i] button, [class*=dialog i] button, [class*=overlay i] button, [class*=popup i] button")
                             .filter(has_text=re.compile(r"^\s*(delete|confirm|yes|remove|ok)\s*$", re.I))])
    if btn is not None:
        highlight(btn)
        btn.click()
        pg.wait_for_timeout(2000)
        return True
    return False


def rate_plans(context, page):
    rooms = CONFIG.get("rooms") or []
    keep_ids = {r_[k] for r_ in rooms for k in ("bnrnbf", "bnrbf2") if r_.get(k)}
    if not keep_ids:
        note("没有读到匹配值（BNRNBF / BNRBF2 的价格计划 ID），为安全起见跳过删除价格计划")
        return "已跳过（没有匹配值）"
    print(f"  要保留的价格计划 ID：{', '.join(sorted(keep_ids))}（匹配值表里 BNRNBF / BNRBF2 两列）")
    pg = open_via_menu(context, page, r"^\s*Rate plans\s*$", r"Add new rate plan|Rate plans", "Rates & Availability → Rate plans",
                       menu_rx=r"^\s*Rates\s*&\s*Availability\s*$")
    plans = read_rate_plans(pg)
    if not plans:
        pause("没读到价格计划列表（找不到 “ID 数字” 的行），请手动删除除保留 ID 以外的价格计划")
        return "手动处理"
    print(f"  页面上共有 {len(plans)} 个价格计划：")
    for p_ in plans:
        print(f"    {'保留' if p_['id'] in keep_ids else '删除'} ｜ ID {p_['id']} ｜ {p_['name'][:60]}")
    kept = [p_ for p_ in plans if p_["id"] in keep_ids]
    targets = [p_ for p_ in plans if p_["id"] not in keep_ids]
    missing = sorted(keep_ids - {p_["id"] for p_ in plans})
    if not kept:
        pause("页面上一个要保留的价格计划 ID 都没看到（可能列表没加载完，或 BK ID 对不上），为安全起见不删除任何计划")
        return "手动处理"
    if missing:
        note(f"匹配值里的这些价格计划 ID 没在页面上看到：{', '.join(missing)}（脚本不会新建，请核对）")
    for p_ in targets:
        REPORT.append((f"价格计划 ID {p_['id']}", p_["name"][:60], "Delete"))
    for p_ in kept:
        REPORT.append((f"价格计划 ID {p_['id']}", p_["name"][:60], "保留"))
    if not targets:
        print("  ✔ 页面上只有要保留的价格计划，无需删除")
        return "已检查（无需删除）"
    if DRY_RUN:
        print(f"[仅检查] 正式运行时会逐个删除上面标「删除」的 {len(targets)} 个价格计划")
        return "已检查"
    if not ask(f"确认删除上面 {len(targets)} 个价格计划（保留 {len(kept)} 个）?"):
        return "已跳过（未删除）"
    skipped = set()
    done = 0
    for _ in range(len(targets) + 4):
        plans = read_rate_plans(pg) or []
        keepers = [p_ for p_ in plans if p_["id"] in keep_ids]
        if len(keepers) < len(kept):
            note("删除过程中发现要保留的价格计划少了（可能被连带删除），已停止，请马上到后台核对")
            return "已停止（保留计划数量减少）"
        todo = [p_ for p_ in plans if p_["id"] not in keep_ids and p_["id"] not in skipped]
        if not todo:
            break
        todo.sort(key=lambda p_: 0 if re.search(r"cheaper than", p_["text"], re.I) else 1)    # 先删派生计划，最后删被引用的 Standard Rate
        t = todo[0]
        if rp_depends_on(keepers, t):
            note(f"价格计划 {t['id']}（{t['name'][:40]}）被要保留的计划引用（cheaper than …），删它可能连带删掉保留的计划，已跳过，请手动处理")
            skipped.add(t["id"])
            continue
        print(f"  删除：ID {t['id']} ｜ {t['name'][:60]}")
        act = rp_tag_actions(pg, t["id"])
        if act and not act["hasDel"] and act["hasChev"]:
            chev = first_visible(pg, [lambda r: r.locator("[data-hz-rp-act='chev']")])
            if chev is not None:
                highlight(chev)
                chev.click()
                pg.wait_for_timeout(800)
                act = rp_tag_actions(pg, t["id"])
        dele = first_visible(pg, [lambda r: r.locator("[data-hz-rp-act='delete']")]) if act and act["hasDel"] else None
        if dele is None:
            pause(f"没找到价格计划 {t['id']} 展开后右下角的红色 Delete，请手动删除它，完成后按 Enter")
            skipped.add(t["id"])
            continue
        highlight(dele)
        arm_dialog(pg)
        dele.click()
        if not rp_confirm_delete(pg):
            print("  （没有看到二次确认弹窗，按直接删除处理）")
        print("  已点 Delete，等待几秒让后台处理 …")
        pg.wait_for_timeout(5000)
        left = rp_reload_read(pg)
        if any(p_["id"] == t["id"] for p_ in left):
            print("  列表里还有它，再等几秒后刷新确认 …")
            pg.wait_for_timeout(6000)
            left = rp_reload_read(pg)
        if any(p_["id"] == t["id"] for p_ in left):
            note(f"点了 Delete，但价格计划 {t['id']} 仍在列表里（可能需要先处理弹窗/依赖），请手动核对")
            skipped.add(t["id"])
        else:
            print(f"  ✔ 已删除 ID {t['id']}")
            done += 1
    print("  全部删完，等待几秒后刷新页面做最终核对 …")
    pg.wait_for_timeout(6000)
    final = rp_reload_read(pg)
    if {p_["id"] for p_ in final} != keep_ids:
        print("  还没有只剩保留的计划，再等几秒刷新一次 …")
        pg.wait_for_timeout(8000)
        final = rp_reload_read(pg)
    rest = [p_ for p_ in final if p_["id"] not in keep_ids]
    print(f"  删除完成：本次删除 {done} 个；刷新后页面剩 {len(final)} 个价格计划：" + "、".join(f"{p_['name'][:20]}（ID {p_['id']}）" for p_ in final))
    if rest:
        note(f"刷新后还剩 {len(rest)} 个非保留的价格计划没删掉：{', '.join(p_['id'] for p_ in rest)}")
    elif {p_["id"] for p_ in final} == keep_ids:
        print(f"  ✔ 核对通过：只剩要保留的 {len(keep_ids)} 个价格计划")
    else:
        note("刷新后保留的价格计划不全，请到后台核对")
    return f"已删除 {done} 个，刷新后剩 {len(final)} 个（保留 {len([p_ for p_ in final if p_['id'] in keep_ids])} 个）"



# ================= 第 7 步：General info → Status 切到 Ready to open =================
STATUS_REMARK = "P wants to be ob."          # 从 Parked business 切到 Ready to open 一律用这一句

STATUS_JS = "() => {" + HZ_COMMON_JS + r"""
  document.querySelectorAll('[data-hz-st]').forEach(e => e.removeAttribute('data-hz-st'));
  const norm = s => (s || '').replace(/\s+/g, ' ').trim();
  const sels = [...document.querySelectorAll('select')].filter(sl => [...sl.options].some(o => /^ready to open$/i.test(norm(o.text))));
  if (!sels.length) return {found: false};
  const sel = sels[0];
  sel.setAttribute('data-hz-st', 'select');
  sel.scrollIntoView({block: 'center'});
  const cur = sel.options[sel.selectedIndex] ? norm(sel.options[sel.selectedIndex].text) : '';
  const sb = sel.getBoundingClientRect();
  const ta = [...document.querySelectorAll('textarea')].find(t => (t.compareDocumentPosition(sel) & Node.DOCUMENT_POSITION_PRECEDING) && vis(t)
      && t.getBoundingClientRect().top - sb.top < 400);
  if (ta) ta.setAttribute('data-hz-st', 'remarks');
  const labelOf = c => {
    let t = '';
    if (c.id) { const l = document.querySelector('label[for="' + c.id.replace(/"/g, '\\"') + '"]'); if (l) t = norm(l.innerText); }
    if (!t) { const l = c.closest('label'); if (l) t = norm(l.innerText); }
    if (!t) { let n = c.nextSibling; while (n && !t) { t = norm(n.textContent); n = n.nextSibling; } }
    if (!t && c.parentElement) t = norm(c.parentElement.innerText);
    return t.slice(0, 120);
  };
  const cbs = [];
  [...document.querySelectorAll('input[type=checkbox]')].forEach(c => {
    const r = c.getBoundingClientRect();
    if (!vis(c) || r.top <= sb.top + 5 || r.top - sb.top > 1200) return;
    c.setAttribute('data-hz-st', 'cb' + cbs.length);
    cbs.push({label: labelOf(c), checked: c.checked});
  });
  return {found: true, cur, remarks: ta ? ta.value : null, hasRemarks: !!ta, cbs};
}"""


def read_status(pg):
    for r_ in roots(pg):
        try:
            x = r_.evaluate(STATUS_JS)
        except Exception:
            continue
        if x and x.get("found"):
            return r_, x
    return None, None


def find_status_controls(pg):
    """直接用 Playwright 找：含 Ready to open 选项的下拉框，以及它下面最近的备注框（不依赖页面里临时打的标记）"""
    for root in roots(pg):
        try:
            sels = visible(root.locator("select"))
        except Exception:
            continue
        for sel in sels:
            try:
                opts = sel.evaluate("e => [...e.options].map(o => o.text.replace(/\\s+/g, ' ').trim())")
            except Exception:
                continue
            if not any(re.fullmatch(r"ready to open", o, re.I) for o in opts):
                continue
            ta = find_status_remarks(root, sel)
            return sel, ta
    return None, None


def find_status_remarks(root, sel):
    try:
        sb = sel.bounding_box()
        best = None
        for t in visible(root.locator("textarea")):
            bb = t.bounding_box()
            if not bb or not sb or bb["y"] < sb["y"] - 5:
                continue
            if best is None or bb["y"] < best[0]:
                best = (bb["y"], t)
        if best:
            return best[1]
        for t in visible(root.locator("textarea[name*=remark i], textarea[name*=comment i], textarea[id*=remark i]")):
            return t
    except Exception:
        pass
    return None


def _status_rto_core(context, page):
    pg = open_page(page, "general_info")
    root, x = read_status(pg)
    if x is None:
        pause("General info 页面里没找到 Status 下拉框（含 Ready to open 选项），请手动：Status 选 Ready to open，备注写 “P wants to be ob.”，Save")
        return "手动处理"
    cur = x["cur"]
    print(f"  当前 Status：{cur}")
    already = bool(re.match(r"ready to open", cur, re.I))
    if already:
        print("  Status 已经是 Ready to open，不用再切")
        REPORT.append(("Status", cur, "无需修改"))
    else:
        REPORT.append(("Status", cur, f"Ready to open（备注：{STATUS_REMARK}）"))
        if DRY_RUN:
            print(f"[仅检查] 正式运行时：Status 选 Ready to open，备注写「{STATUS_REMARK}」，向下滚动 Save，刷新核对")
        else:
            if not re.match(r"parked business", cur, re.I) and not ask(f"当前 Status 是「{cur}」（不是 Parked business），仍要改成 Ready to open?", manual=True):
                return "已跳过"
            sel, ta = find_status_controls(pg)
            if sel is None:
                sel = first_visible(pg, [lambda r: r.locator("[data-hz-st='select']")])
            if sel is None:
                pause("没点到 Status 下拉框，请手动：Status 选 Ready to open，备注写 “P wants to be ob.”，Save")
                return "手动处理"
            highlight(sel)
            try:
                sel.select_option(label=re.compile(r"^\s*Ready to open\s*$", re.I))
            except Exception:
                try:
                    sel.select_option(label="Ready to open")
                except Exception:
                    pause("Status 选 Ready to open 没成功，请手动选择")
            fire_events(sel)
            pg.wait_for_timeout(1000)
            root_, sel2 = None, None
            for _ in range(6):          # 选完后备注框可能才出现/刷新：重新找
                sel2, ta = find_status_controls(pg)
                if ta is not None:
                    break
                pg.wait_for_timeout(500)
            if ta is None:
                ta = first_visible(pg, [lambda r: r.locator("[data-hz-st='remarks']"), lambda r: r.locator("textarea")])
            if ta is None:
                pause(f"没找到 Status change remarks 备注框，请手动填写：{STATUS_REMARK}，再点 Save")
                return "手动处理"
            highlight(ta)
            if not fill_verified(ta, STATUS_REMARK):
                note(f"Status change remarks 没填成功，请手动填：{STATUS_REMARK}")
            save(pg, f"Status → Ready to open（备注：{STATUS_REMARK}）", near=sel)
            pg.wait_for_timeout(2500)
            pg = open_page(pg, "general_info")          # 刷新
            root, x = read_status(pg)
            if x and re.match(r"ready to open", x["cur"], re.I):
                print(f"  ✔ 刷新后核对：Status = {x['cur']}")
            else:
                note(f"刷新后 Status 不是 Ready to open（读到：{x['cur'] if x else '没读到'}），请到后台核对")
                return "状态没切成功"
    if x is None:
        return "已完成"
    # ---- Status 下方的小框：untick
    cbs = [c for c in x["cbs"] if not re.search(r"estimated", c["label"], re.I)]
    print("  Status 下方的复选框：" + (" ｜ ".join(("☑" if c["checked"] else "☐") + c["label"][:50] for c in cbs) or "（没有）"))
    idx = [i for i, c in enumerate(x["cbs"]) if c["checked"] and not re.search(r"estimated", c["label"], re.I)]
    if not idx:
        print("  下方没有已勾选的小框，无需 untick")
        return "已完成（状态已是 Ready to open；下方小框本来就未勾选）"
    if len(idx) > 1 and not DRY_RUN:
        flush_stdin()
        for k, i in enumerate(idx, 1):
            print(f"    {k}. {x['cbs'][i]['label'][:80]}")
        ans = input("  下面有多个已勾选的小框，要取消勾选哪些（编号，多个用空格；直接回车 = 全部取消）：").strip()
        if ans:
            pick = {int(n) for n in re.findall(r"\d+", ans)}
            idx = [i for k, i in enumerate(idx, 1) if k in pick]
    labels = [x["cbs"][i]["label"][:60] for i in idx]
    REPORT.append(("Status 下方的小框", "已勾选：" + "；".join(labels), "untick"))
    if DRY_RUN:
        print("[仅检查] 正式运行时：取消勾选 " + "；".join(labels) + "，Save，刷新核对")
        return "已检查"
    first = None
    for i in idx:
        cb = first_visible(pg, [lambda r: r.locator(f"[data-hz-st='cb{i}']")])
        if cb is None:
            note(f"没点到小框「{x['cbs'][i]['label'][:40]}」，请手动取消勾选")
            continue
        highlight(cb)
        if not set_checkbox(cb, False):
            note(f"取消勾选「{x['cbs'][i]['label'][:40]}」没成功，请手动处理")
        first = first or cb
    save(pg, "取消勾选 Status 下方的小框", near=first)
    pg.wait_for_timeout(2500)
    pg = open_page(pg, "general_info")
    root, x2 = read_status(pg)
    still = [c["label"][:40] for c in (x2["cbs"] if x2 else []) if c["checked"] and x2["cbs"].index(c) in idx]
    if x2 and not still:
        print("  ✔ 刷新后核对：小框已取消勾选；Status = " + x2["cur"])
    else:
        note("刷新后小框仍是勾选状态：" + "；".join(still) + "，请手动核对")
    return "已完成（Ready to open；小框已 untick）"



VAT_JS = r"""
() => {
  const norm = s => (s || '').replace(/\s+/g, ' ').trim();
  const vis = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  const labs = [...document.querySelectorAll('td, th, div, span, label, dt')].filter(e => {
    const t = norm([...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join(' '));
    return t.length < 40 && /^VAT\s*\/\s*Sales\s*Tax\b/i.test(t);
  });
  if (!labs.length) return {found: false};
  const lab = labs[0];
  let row = lab;
  for (let k = 0; k < 4 && row.parentElement; k++) {
    if (norm(row.innerText).length > norm(lab.innerText).length + 1) break;
    row = row.parentElement;
  }
  try { row.scrollIntoView({block: 'center'}); row.style.outline = '3px solid #e91e63'; } catch (e) {}
  const extra = [...row.querySelectorAll('select')].map(s => s.options[s.selectedIndex] ? norm(s.options[s.selectedIndex].textContent) : '')
    .concat([...row.querySelectorAll('input[type=text], input:not([type])')].map(i => i.value))
    .concat([...row.querySelectorAll('input[type=radio]:checked, input[type=checkbox]:checked')].map(i => {
      const l = i.id && document.querySelector('label[for="' + i.id + '"]'); return l ? norm(l.innerText) : (i.value || '');
    }));
  return {found: true, text: norm(row.innerText).slice(0, 300), extra: extra.filter(Boolean)};
}
"""


def vat_check(context, page):
    """General info 页面往下拉，看 VAT / Sales Tax 是不是 6%（included）；不是就汇报，不改任何东西"""
    pg = open_page(page, "general_info")
    info = None
    for _ in range(6):
        for r_ in roots(pg):
            try:
                x = r_.evaluate(VAT_JS)
            except Exception:
                continue
            if x and x.get("found"):
                info = x
                break
        if info:
            break
        pg.wait_for_timeout(800)
    if not info:
        REPORT.append(("VAT / Sales Tax", "没找到这一行", "请手动查看"))
        note("General info 页面上没找到 VAT / Sales Tax 这一行，请手动检查是不是 6% included")
        return "VAT 没找到，需人工查看"
    txt = re.sub(r"^\s*VAT\s*/\s*Sales\s*Tax\s*", "", info["text"], flags=re.I).strip()
    full = (txt + " " + " ".join(info.get("extra", []))).strip()
    print(f"  VAT / Sales Tax：{full or '（空）'}")
    pct = re.findall(r"(\d+(?:\.\d+)?)\s*%", full)
    excl = re.search(r"exclu|not\s+included|no\s+vat", full, re.I)
    if pct and float(pct[0]) == 6 and not excl:
        print("  ✔ VAT / Sales Tax 已设置 6%" + ("（included）" if re.search(r"inclu", full, re.I) else ""))
        REPORT.append(("VAT / Sales Tax", full[:80], "6%，无需处理"))
        return "VAT 6% ✔"
    REPORT.append(("VAT / Sales Tax", full[:80] or "（空）", "不是 6% included，需要处理"))
    note(f"VAT / Sales Tax 不是 6% included：页面上是「{full[:80] or '空'}」")
    return f"VAT 不是 6% included（{full[:40] or '空'}）"


def generate_url(context, page):
    """（参考亚朵）hoffice generate_url 页 → 点 Thats ok；找不到就退回 Internal → Hotel config → Generate url"""
    REPORT.append(("Generate url → Thats ok", "-", "执行"))
    if DRY_RUN:
        print("[仅检查] 不执行 Generate url")
        return "已检查"
    if not ask("执行 Generate url（Thats ok）?"):
        return "已跳过"
    hoffice = f"https://hoffice.booking.com/hoteladmin/generate_url.html?hotel_id={BK}"
    pg = context.new_page()
    STATE["page"] = pg
    pg.goto(hoffice)
    pg.wait_for_load_state("domcontentloaded")
    pg.wait_for_timeout(1500)
    ok_rx = re.compile(r"that.?s ok", re.I)
    pn = css(pg, "input[name=pagename]")
    if pn is not None:
        try:
            print(f"  Booking URL 页面名：{pn.input_value()}")
        except Exception:
            pass
    ok = first_visible(pg, [lambda r: r.locator("input[name=update], button[name=update]"),
                            lambda r: r.locator("input[value='Thats ok'], input[value=\"That's ok\"]"),
                            lambda r: r.get_by_role("button", name=ok_rx),
                            lambda r: r.get_by_text(ok_rx)])
    if ok is None:          # 退回：Internal → Hotel config → Generate url
        pg.close()
        page = open_page(page, "hotel_config")
        btn = first_visible(page, [lambda r: r.get_by_role("link", name=re.compile(r"generate url", re.I)),
                                   lambda r: r.get_by_role("button", name=re.compile(r"generate url", re.I))])
        if btn is None:
            pause("未找到 Generate url，请手动点击 Generate url，并在新页面点 Thats ok，然后关闭该页面")
            return "手动处理"
        pg = click_maybe_popup(context, page, btn)
        ok = first_visible(pg, [lambda r: r.get_by_role("button", name=ok_rx), lambda r: r.get_by_text(ok_rx),
                                lambda r: r.locator("input[value*=ok i]")])
    if ok is None:
        pause("请在 Generate url 页面点击 Thats ok")
    else:
        click_el(pg, ok, wait=2500)
        try:
            body = re.sub(r"\s+", " ", pg.locator("body").inner_text(timeout=3000))[:160]
            print(f"  点击 Thats ok 后页面：{body}")
        except Exception:
            pass
    if pg is not page and not pg.is_closed():
        pg.close()
    page.bring_to_front()
    STATE["page"] = page
    return "已完成"


def status_rto(context, page):
    """v3.30：不再切换 Status、不再 untick 小框；这一步只检查 General info 里的 VAT / Sales Tax 是不是 6%（只读不改）"""
    try:
        return vat_check(context, page)
    except Exception as e:
        note(f"VAT 检查出错（{type(e).__name__}），请手动看 General info 页面里的 VAT / Sales Tax 是否 6% included")
        return "VAT 检查出错"


# ================= 第 10 步：Property → Room details（只保留匹配值里的房型） =================
ROOM_LIST_JS = "(a) => {" + HZ_COMMON_JS + r"""
  const norm = s => (s || '').replace(/\s+/g, ' ').trim();
  document.querySelectorAll('[data-hz-rm-row]').forEach(e => e.removeAttribute('data-hz-rm-row'));
  const all = allEls();
  const rx = new RegExp('(?:^|\\D)(' + a.prefix + '\\d{2})(?:\\D|$)');
  const hits = [], seen = new Set();
  for (const e of all) {
    const t = own(e); const m = t.length < 200 ? rx.exec(t) : null;
    if (m && !seen.has(m[1])) { seen.add(m[1]); hits.push({id: m[1], el: e}); }
  }
  if (!hits.length) return {found: false};
  const rooms = hits.map(h => {
    let row = h.el;
    while (row.parentElement && row.parentElement !== document.body) {
      if (hits.some(o => o.id !== h.id && row.parentElement.contains(o.el))) break;
      row = row.parentElement;
    }
    row.setAttribute('data-hz-rm-row', h.id);
    const lines = (row.innerText || '').split('\n').map(norm).filter(Boolean);
    return {id: h.id, lines: lines.slice(0, 6), name: lines.slice(0, 3).join(' '), text: lines.join(' | ').slice(0, 300)};
  });
  return {found: true, rooms};
}"""

ROOM_ACT_JS = "(a) => {" + HZ_COMMON_JS + r"""
  const norm = s => (s || '').replace(/\s+/g, ' ').trim();
  document.querySelectorAll('[data-hz-rm-act]').forEach(e => e.removeAttribute('data-hz-rm-act'));
  const row = document.querySelector('[data-hz-rm-row="' + a.id + '"]');
  if (!row) return {found: false};
  row.scrollIntoView({block: 'center'});
  const ctrls = [...row.querySelectorAll('button, a, [role=button], input[type=button], input[type=submit], span, svg, i')].filter(vis);
  const lab = e => norm(e.innerText || e.value || '') || norm(e.getAttribute('aria-label') || e.getAttribute('title') || '');
  const del = ctrls.find(e => /^(delete|remove)( room( type)?)?$/i.test(lab(e)) || /delete|trash|remove/i.test(e.getAttribute('aria-label') || e.getAttribute('title') || ''));
  if (del) del.setAttribute('data-hz-rm-act', 'delete');
  const ex = [...row.querySelectorAll('[aria-expanded="false"]')].filter(vis);
  if (ex.length) ex[0].setAttribute('data-hz-rm-act', 'chev');
  return {found: true, hasDel: !!del, hasChev: ex.length > 0};
}"""


def read_rooms(pg, prefix, wait_s=10):
    t = 0
    while True:
        for r_ in roots(pg):
            try:
                x = r_.evaluate(ROOM_LIST_JS, {"prefix": prefix})
            except Exception:
                continue
            if x and x.get("found"):
                return x["rooms"]
        if t >= wait_s:
            return None
        pg.wait_for_timeout(500)
        t += 0.5


def room_tag_actions(pg, rid):
    for r_ in roots(pg):
        try:
            x = r_.evaluate(ROOM_ACT_JS, {"id": rid})
        except Exception:
            continue
        if x and x.get("found"):
            return x
    return None


def room_reload_read(pg, prefix):
    try:
        pg.reload()
        pg.wait_for_load_state("domcontentloaded")
    except Exception:
        pass
    pg.wait_for_timeout(2000)
    return read_rooms(pg, prefix) or []


def resolve_room_ids(page_rooms):
    """新版数据没有 BK房型ID：按房型名（英文名或中文名，整行完全一致）和后台房型列表一一对上。
    只在「唯一对应」时才认；有重名/对不上的保持空，相关步骤会跳过该房型（不会乱删、乱改）。"""
    rooms_tbl = [r_ for r_ in (CONFIG.get("rooms") or [])]
    todo = [r_ for r_ in rooms_tbl if not r_.get("bk_room_id")]
    if not todo:
        return True
    taken = {r_["bk_room_id"] for r_ in rooms_tbl if r_.get("bk_room_id")}
    norm = lambda x: re.sub(r"\s+", " ", unicodedata.normalize("NFKC", x or "")).strip().lower()
    for r_ in todo:
        names = {norm(r_["en"]), norm(r_["cn"])} - {""}
        same_tbl = [q for q in todo if norm(q["en"]) == norm(r_["en"])]
        cands = [p_ for p_ in page_rooms if p_["id"] not in taken
                 and any(norm(l_) in names for l_ in (p_.get("lines") or [p_["name"]]))]
        if len(same_tbl) == 1 and len(cands) == 1:
            r_["bk_room_id"] = cands[0]["id"]
            taken.add(cands[0]["id"])
            print(f"  房型「{r_['en']} / {r_['cn']}」→ BK房型ID {cands[0]['id']}（按名称对应）")
        else:
            why = "后台没有同名房型" if not cands else "名称重复，无法唯一确定"
            note(f"房型「{r_['en']} / {r_['cn']}」没能确定 BK房型ID（{why}）：这个房型的删除/编辑会被跳过，请手动处理")
    return all(r_.get("bk_room_id") for r_ in rooms_tbl)


def ensure_room_ids(context, page):
    """需要 BK房型ID 的步骤开始前：缺的话先打开 Property → Room details 按名称对应一次"""
    if all(r_.get("bk_room_id") for r_ in (CONFIG.get("rooms") or [])) or CONFIG.get("_ids_tried"):
        return
    CONFIG["_ids_tried"] = True
    pg = open_via_menu(context, page, r"^\s*Room details\s*$", r"Room details|Room types?|room name", "Property → Room details",
                       menu_rx=r"^\s*Property\s*\d*\s*$")
    resolve_room_ids(read_rooms(pg, BK) or [])


def room_details_cleanup(context, page):
    rooms_tbl = CONFIG.get("rooms") or []
    if rooms_tbl and not all(r_.get("bk_room_id") for r_ in rooms_tbl):
        ensure_room_ids(context, page)          # 新版数据：先按名称对应出 BK房型ID
        if not all(r_.get("bk_room_id") for r_ in rooms_tbl):
            note("有房型没能对应上 BK房型ID，为安全起见跳过删除房型（请手动处理）")
            return "已跳过（房型ID未对应）"
    keep_ids = {r_["bk_room_id"] for r_ in rooms_tbl if r_.get("bk_room_id")}
    if not keep_ids:
        note("没有读到匹配值里的 BK房型ID，为安全起见跳过删除房型")
        return "已跳过（没有匹配值）"
    suffixes = sorted(i[len(BK):] for i in keep_ids if i.startswith(BK))
    print(f"  匹配值里的房型（BK房型ID）：{', '.join(sorted(keep_ids))}（尾号 {', '.join(suffixes)}）；其余本店房型都要删除")
    pg = open_via_menu(context, page, r"^\s*Room details\s*$", r"Room details|Room types?|room name", "Property → Room details",
                       menu_rx=r"^\s*Property\s*\d*\s*$")
    rooms = read_rooms(pg, BK)
    if not rooms:
        pause(f"没在页面上读到本店房型（找不到 {BK}xx 开头的房型 ID），请手动删除表格以外的房型")
        return "手动处理"
    print(f"  页面上共有 {len(rooms)} 个房型：")
    for r_ in rooms:
        print(f"    {'保留' if r_['id'] in keep_ids else '删除'} ｜ ID {r_['id']} ｜ {r_['name'][:60]}")
    kept = [r_ for r_ in rooms if r_["id"] in keep_ids]
    targets = [r_ for r_ in rooms if r_["id"] not in keep_ids]
    missing = sorted(keep_ids - {r_["id"] for r_ in rooms})
    if not kept:
        pause("页面上一个要保留的房型 ID 都没看到（可能页面没加载完，或 BK ID 对不上），为安全起见不删除任何房型")
        return "手动处理"
    if missing:
        note(f"匹配值里的这些房型 ID 没在页面上看到：{', '.join(missing)}（脚本不会新建，请核对）")
    for r_ in targets:
        REPORT.append((f"房型 {r_['id']}", r_["name"][:60], "Delete（不在匹配值表里）"))
    if not targets:
        print("  ✔ 页面上的房型都在匹配值表里，无需删除")
        return "已检查（无需删除）"
    if DRY_RUN:
        print(f"[仅检查] 正式运行时会逐个删除上面标「删除」的 {len(targets)} 个房型")
        return "已检查"
    if not ask(f"确认删除上面 {len(targets)} 个不在匹配值表里的房型（保留 {len(kept)} 个）?"):
        return "已跳过（未删除）"
    skipped, done = set(), 0
    for _ in range(len(targets) + 4):
        rooms = read_rooms(pg, BK) or []
        if len([r_ for r_ in rooms if r_["id"] in keep_ids]) < len(kept):
            note("删除过程中发现要保留的房型少了，已停止，请马上到后台核对")
            return "已停止（保留房型数量减少）"
        todo = [r_ for r_ in rooms if r_["id"] not in keep_ids and r_["id"] not in skipped]
        if not todo:
            break
        t = todo[0]
        print(f"  删除：ID {t['id']} ｜ {t['name'][:60]}")
        act = room_tag_actions(pg, t["id"])
        if act and not act["hasDel"] and act["hasChev"]:
            chev = first_visible(pg, [lambda r: r.locator("[data-hz-rm-act='chev']")])
            if chev is not None:
                highlight(chev)
                chev.click()
                pg.wait_for_timeout(800)
                act = room_tag_actions(pg, t["id"])
        dele = first_visible(pg, [lambda r: r.locator("[data-hz-rm-act='delete']")]) if act and act["hasDel"] else None
        if dele is None:
            pause(f"没找到房型 {t['id']} 这一行的 Delete，请手动删除它，完成后按 Enter")
            skipped.add(t["id"])
            continue
        highlight(dele)
        arm_dialog(pg)
        dele.click()
        if not rp_confirm_delete(pg):
            print("  （没有看到二次确认弹窗，按直接删除处理）")
        print("  已点 Delete，等待几秒让后台处理 …")
        pg.wait_for_timeout(5000)
        left = room_reload_read(pg, BK)
        if any(r_["id"] == t["id"] for r_ in left):
            print("  列表里还有它，再等几秒后刷新确认 …")
            pg.wait_for_timeout(6000)
            left = room_reload_read(pg, BK)
        if any(r_["id"] == t["id"] for r_ in left):
            note(f"点了 Delete，但房型 {t['id']} 仍在列表里（可能被价格计划/库存占用，或弹窗没确认），请手动核对")
            skipped.add(t["id"])
        else:
            print(f"  ✔ 已删除 ID {t['id']}")
            done += 1
    print("  全部处理完，等待几秒后刷新页面做最终核对 …")
    pg.wait_for_timeout(5000)
    final = room_reload_read(pg, BK)
    rest = [r_ for r_ in final if r_["id"] not in keep_ids]
    print(f"  刷新后页面剩 {len(final)} 个房型：{', '.join(r_['id'] for r_ in final)}")
    if rest:
        note(f"刷新后还剩 {len(rest)} 个不在匹配值表里的房型没删掉：{', '.join(r_['id'] for r_ in rest)}")
    elif {r_["id"] for r_ in final} >= keep_ids:
        print(f"  ✔ 核对通过：只剩匹配值表里的 {len(keep_ids)} 个房型")
    else:
        note("刷新后保留的房型不全，请到后台核对")
    return f"已删除 {done} 个，刷新后剩 {len(final)} 个"



# ================= 第 11 步：Property → Room details → 各房型 Edit（Custom name / 房间数 / 床型 / 儿童婴儿） =================
CUSTOM_NAME_SRC = "cn"      # Custom name 用匹配值里的哪一列：cn = 中文房型名；en = 英文房型名；code = 华住房型ID
BED_TYPES = {"t1": "Single", "t2": "Double", "t6": "Large Double", "t3": "Extra large Double",
             "t4": "Bunk Bed", "t5": "Sofa Bed", "t7": "Futon Mat"}


def bed_key_for_cm(cm):
    if 90 <= cm <= 130:
        return "t1"
    if 131 <= cm <= 150:
        return "t2"
    if 151 <= cm <= 180:
        return "t6"
    if 181 <= cm <= 210:
        return "t3"
    return None


def parse_beds(text):
    """'2张1.2*2米床' → [('t1', 2, 120)]；宽度取长宽里较小的一个（米 ×100 = 厘米）；括号里写沙发/上下铺/榻榻米的按对应床型。
    返回 (床型列表 [(key, 数量, 宽cm)], 无法识别的片段 [str])"""
    t = unicodedata.normalize("NFKC", str(text or ""))
    # 英文写法：1x 2*1.8m bed → 1张2*1.8米（数量x 长*宽m）
    t = re.sub(r"(\d+)\s*[xX×]\s+(\d+(?:\.\d+)?)\s*\*\s*(\d+(?:\.\d+)?)\s*m\b", r"\1张\2*\3米", t, flags=re.I)
    rx = re.compile(r"(?:(\d+)\s*张)?\s*(\d+(?:\.\d+)?)\s*[*×xX]\s*(\d+(?:\.\d+)?)(?:\s*米)?")
    ms = list(rx.finditer(t))
    items, bad = [], []
    for i, m in enumerate(ms):
        tail = t[m.end(): ms[i + 1].start() if i + 1 < len(ms) else len(t)]
        qty = int(m.group(1) or 1)
        w = min(float(m.group(2)), float(m.group(3)))
        cm = round(w * 100) if w < 10 else round(w)
        note_ = tail
        if "沙发" in note_ or re.search(r"sofa", note_, re.I):
            key = "t5"
        elif "上下" in note_ or re.search(r"bunk", note_, re.I):
            key = "t4"
        elif "榻榻米" in note_ and "床" not in note_.replace("榻榻米", ""):
            key = "t7"
        else:
            key = bed_key_for_cm(cm)
        if key is None:
            bad.append(f"{m.group(0)}（宽 {cm} cm 不在 90-210 cm 范围内）")
        else:
            items.append((key, qty, cm))
    if not ms:      # 只写宽度的写法，例如 1.2（沙发床）1.8
        for m in re.finditer(r"(\d+(?:\.\d+)?)\s*米?\s*(?:[（(]([^）)]*)[）)])?", t):
            w = float(m.group(1))
            if not 0.9 <= w <= 2.1:
                continue
            cm = round(w * 100)
            nt = m.group(2) or ""
            key = "t5" if "沙发" in nt else "t4" if "上下" in nt else bed_key_for_cm(cm)
            if key:
                items.append((key, 1, cm))
    if not items and not bad:
        bad.append(f"没有识别出床宽：{t}")
    merged = {}
    for key, qty, cm in items:
        merged[key] = merged.get(key, [0, cm])
        merged[key][0] += qty
    return [(k, v[0], v[1]) for k, v in merged.items()], bad


ROOM_EDIT_JS = "(a) => {" + HZ_COMMON_JS + r"""
  const norm = s => (s || '').replace(/\s+/g, ' ').trim();
  document.querySelectorAll('[data-hz-rm-edit]').forEach(e => e.removeAttribute('data-hz-rm-edit'));
  const row = document.querySelector('[data-hz-rm-row="' + a.id + '"]');
  if (!row) return {found: false};
  row.scrollIntoView({block: 'center'});
  const cands = [...row.querySelectorAll('a, button, [role=button], input[type=button], input[type=submit], span')].filter(vis);
  const lab = e => norm(e.innerText || e.value || '') || norm(e.getAttribute('aria-label') || e.getAttribute('title') || '');
  const ed = cands.find(e => /^edit( room( type)?| details)?$/i.test(lab(e)));
  if (ed) ed.setAttribute('data-hz-rm-edit', '1');
  const ex = [...row.querySelectorAll('[aria-expanded="false"]')].filter(vis);
  return {found: true, hasEdit: !!ed, hasChev: ex.length > 0, labels: [...new Set(cands.map(lab).filter(Boolean))].slice(0, 12)};
}"""

BED_JS = "(a) => {" + HZ_COMMON_JS + r"""
  const norm = s => (s || '').replace(/\s+/g, ' ').trim();
  document.querySelectorAll('[data-hz-bk]').forEach(e => e.removeAttribute('data-hz-bk'));
  document.querySelectorAll('[data-hz-bn]').forEach(e => e.removeAttribute('data-hz-bn'));
  const sels = [...document.querySelectorAll('select')].filter(vis);
  const opts = s => [...s.options].map(o => norm(o.textContent));
  const isCount = s => opts(s).some(t => /number of beds/i.test(t));
  const isKind = s => !isCount(s) && opts(s).some(t => /\d+\s*[-–]\s*\d+\s*cm|bunk bed|sofa bed|futon/i.test(t));
  const pos = e => { const r = e.getBoundingClientRect(); return {x: r.left, y: (r.top + r.bottom) / 2}; };
  const kinds = sels.filter(isKind).sort((a1, b1) => pos(a1).y - pos(b1).y || pos(a1).x - pos(b1).x);
  const counts = sels.filter(isCount);
  const used = new Set(); const rows = [];
  kinds.forEach((k, i) => {
    const kp = pos(k);
    const c = counts.filter(x => !used.has(x) && pos(x).x > kp.x).sort((a1, b1) => Math.abs(pos(a1).y - kp.y) - Math.abs(pos(b1).y - kp.y))[0];
    if (!c || Math.abs(pos(c).y - kp.y) > 60) return;
    used.add(c); k.setAttribute('data-hz-bk', String(i)); c.setAttribute('data-hz-bn', String(i));
    const sel = s => s.selectedIndex >= 0 ? norm(s.options[s.selectedIndex].textContent) : '';
    rows.push({i, kindOpts: opts(k), kindSel: sel(k), countOpts: opts(c), countSel: sel(c)});
  });
  return {found: rows.length > 0, rows};
}"""

OCC_JS = "(a) => {" + HZ_COMMON_JS + r"""
  document.querySelectorAll('[data-hz-plus="' + a.key + '"]').forEach(e => e.removeAttribute('data-hz-plus'));
  const rx = new RegExp(a.rx, 'i'); const all = allEls();
  const labels = all.filter(e => { const t = own(e); return t && t.length < 50 && rx.test(t); });
  for (const lb of labels) {
    let c = lb;
    for (let i = 0; i < 6 && c.parentElement; i++) {
      c = c.parentElement;
      const btns = [...c.querySelectorAll('button, [role=button], a, span')].filter(vis);
      const pl = btns.filter(b => /^[+＋]$/.test((b.innerText || '').trim()) || /increase|plus|add one|more/i.test(b.getAttribute('aria-label') || b.getAttribute('title') || ''));
      if (!pl.length) continue;
      const lr = lb.getBoundingClientRect(); const lx = lr.left + lr.width / 2, ly = lr.top + lr.height / 2;
      pl.sort((x, y) => { const rx_ = x.getBoundingClientRect(), ry = y.getBoundingClientRect();
        return Math.hypot(rx_.left - lx, (rx_.top - ly) * 2) - Math.hypot(ry.left - lx, (ry.top - ly) * 2); });
      const plus = pl[0]; plus.setAttribute('data-hz-plus', a.key);
      plus.scrollIntoView({block: 'center'});
      let val = '', p = plus.parentElement;
      for (let j = 0; j < 3 && p && !val; j++, p = p.parentElement) {
        const inp = p.querySelector('input:not([type=hidden])'); if (inp && inp.value !== '') { val = inp.value; break; }
        const tx = [...p.querySelectorAll('*')].map(own).find(t => /^\d+$/.test(t)); if (tx) val = tx;
      }
      const dis = plus.disabled === true || plus.getAttribute('aria-disabled') === 'true' || /disabled/i.test(plus.className || '')
        || getComputedStyle(plus).pointerEvents === 'none';
      return {found: true, value: val, disabled: dis};
    }
  }
  return {found: false};
}"""

EXPAND_JS = "(a) => {" + HZ_COMMON_JS + r"""
  document.querySelectorAll('[data-hz-exp]').forEach(e => e.removeAttribute('data-hz-exp'));
  const rx = new RegExp(a.rx, 'i');
  const h = allEls().find(e => { const t = own(e); return t && t.length < 60 && rx.test(t); });
  if (!h) return {found: false};
  let c = h;
  for (let i = 0; i < 4 && c; i++, c = c.parentElement) {
    if (c.getAttribute && c.getAttribute('aria-expanded') === 'false') { c.setAttribute('data-hz-exp', '1'); return {found: true, collapsed: true}; }
  }
  return {found: true, collapsed: false};
}"""


def expand_if_collapsed(pg, rx):
    for r_ in roots(pg):
        try:
            x = r_.evaluate(EXPAND_JS, {"rx": rx})
        except Exception:
            continue
        if x and x.get("found"):
            if x.get("collapsed"):
                el = first_visible(pg, [lambda r: r.locator("[data-hz-exp='1']")])
                if el is not None:
                    click_el(pg, el, wait=800)
                    return True
            return False
    return False


def edit_actions(pg, rid):
    for r_ in roots(pg):
        try:
            x = r_.evaluate(ROOM_EDIT_JS, {"id": rid})
        except Exception:
            continue
        if x and x.get("found"):
            return x
    return None


def open_room_edit(context, pg, rid, list_url):
    """回到房型列表 → 找到该房型那一行 → 点 Edit；返回编辑页（失败返回 None）"""
    if list_url:
        try:
            pg.goto(list_url)
            pg.wait_for_load_state("domcontentloaded")
        except Exception:
            pass
        pg.wait_for_timeout(1500)
    rooms = read_rooms(pg, BK)
    if not rooms or not any(r_["id"] == rid for r_ in rooms):
        return None
    act = edit_actions(pg, rid)
    if act and not act["hasEdit"] and act["hasChev"]:
        room_tag_actions(pg, rid)
        chev = first_visible(pg, [lambda r: r.locator("[data-hz-rm-act='chev']")])
        if chev is not None:
            click_el(pg, chev, wait=800)
            act = edit_actions(pg, rid)
    edit = first_visible(pg, [lambda r: r.locator("[data-hz-rm-edit='1']")]) if act and act["hasEdit"] else None
    if edit is None:
        print(f"  这一行上能点的按钮文字有：{(act or {}).get('labels')}")
        return None
    new = click_maybe_popup(context, pg, edit, wait=2500)
    new.wait_for_timeout(1500)
    arm_dialog(new)
    return new


def edit_text_input(pg, label_rx):
    """label 文字后面的第一个输入框（Custom name / Number of rooms / Local room name；支持老式表格 td）"""
    low = label_rx.lower()
    tr_xp = (f"xpath=(//tr[td[contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'{low}') "
             f"and string-length(normalize-space(.))<60]]//input[(not(@type) or @type='text' or @type='number') and not(@type='hidden')])[1]")
    makers = [lambda r: r.get_by_label(re.compile(label_rx, re.I)),
              lambda r: r.locator(f"xpath=(//*[self::label or self::span or self::div or self::p or self::td or self::th or self::b or self::strong]"
                                  f"[string-length(normalize-space(text()))<60 and "
                                  f"contains(translate(normalize-space(text()),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'{low}')]"
                                  f"/following::input[not(@type='hidden') and not(@type='checkbox') and not(@type='radio')][1])[1]"),
              lambda r: r.locator(tr_xp)]
    return first_visible(pg, makers)


def local_lang_select(pg):
    """Local room name 右边的语言下拉"""
    return first_visible(pg, [lambda r: r.locator(
        "xpath=(//tr[td[contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'local room name') "
        "and string-length(normalize-space(.))<60]]//select)[1]")])


def fire_events(el):
    try:
        el.evaluate("e => { e.dispatchEvent(new Event('input', {bubbles: true})); e.dispatchEvent(new Event('change', {bubbles: true})); e.blur && e.blur(); }")
    except Exception:
        pass


def read_bed_rows(pg):
    for r_ in roots(pg):
        try:
            x = r_.evaluate(BED_JS, {})
        except Exception:
            continue
        if x and x.get("found"):
            return x["rows"]
    return None


def bed_option_index(opts, key, cm):
    """在 What kind of beds 的下拉选项里找对应床型；返回序号或 None"""
    kw = {"t4": r"bunk", "t5": r"sofa", "t7": r"futon"}
    if key in kw:
        for i, t in enumerate(opts):
            if re.search(kw[key], t, re.I):
                return i
        return None
    for i, t in enumerate(opts):
        m = re.search(r"(\d+)\s*[-–]\s*(\d+)\s*cm", t)
        if m and int(m.group(1)) <= cm <= int(m.group(2)) and not re.search(r"bunk|sofa|futon", t, re.I):
            return i
    names = {"t1": r"single", "t2": r"^double", "t6": r"^large|king size(?!.*super)", "t3": r"extra.?large|super.?king"}
    for i, t in enumerate(opts):
        if re.search(names.get(key, "$^"), t, re.I) and not (key == "t6" and re.search(r"extra", t, re.I)):
            return i
    return None


def set_bed_rows(pg, beds):
    """beds = [(key, 数量, 宽cm)]；填 Standard arrangement 的前 N 行（需要时点 Add another bed）。返回读回的行列表"""
    for idx, (key, q, cm) in enumerate(beds):
        rows = read_bed_rows(pg)
        if rows is None:
            return None
        if len(rows) <= idx:
            add = first_visible(pg, [lambda r: r.get_by_role("button", name=re.compile(r"add another bed", re.I)),
                                     lambda r: r.get_by_text(re.compile(r"add another bed", re.I))])
            if add is None:
                note(f"需要第 {idx + 1} 行床型，但没找到 Add another bed，请手动加")
                break
            click_el(pg, add, wait=700)
            rows = read_bed_rows(pg) or rows
            if len(rows) <= idx:
                note(f"点了 Add another bed 但没出现第 {idx + 1} 行床型")
                break
        row = rows[idx]
        ki = bed_option_index(row["kindOpts"], key, cm)
        if ki is None:
            note(f"床型下拉里没找到「{BED_TYPES[key]}」（{cm}cm），选项有：{row['kindOpts']}")
            continue
        ks = first_visible(pg, [lambda r: r.locator(f"select[data-hz-bk='{row['i']}']")])
        if ks is None:
            note(f"没定位到第 {idx + 1} 行的床型下拉（编号 {row['i']}）")
            continue
        try:
            highlight(ks)
            ks.select_option(index=ki, timeout=4000)
            fire_events(ks)
        except Exception as e:
            note(f"第 {idx + 1} 行床型下拉选择失败：{(str(e).splitlines() or [''])[0][:100]}")
            continue
        pg.wait_for_timeout(500)
        rows2 = read_bed_rows(pg) or []          # 选完床型页面可能重绘，重新定位
        row2 = rows2[idx] if len(rows2) > idx else row
        ci = next((i for i, t in enumerate(row2["countOpts"]) if t.strip() == str(q)), None)
        if ci is None:
            note(f"Number of beds 下拉里没有 {q}，选项有：{row2['countOpts']}")
            continue
        cs = first_visible(pg, [lambda r: r.locator(f"select[data-hz-bn='{row2['i']}']")])
        if cs is None:
            note(f"没定位到第 {idx + 1} 行的 Number of beds 下拉")
            continue
        try:
            highlight(cs)
            cs.select_option(index=ci, timeout=4000)
            fire_events(cs)
        except Exception as e:
            note(f"第 {idx + 1} 行 Number of beds 选择失败：{(str(e).splitlines() or [''])[0][:100]}")
        pg.wait_for_timeout(400)
    return read_bed_rows(pg)


KEEP_BED = {}          # 房型ID → True：后台已经有填好的床型，不改、不比对


def beds_prefilled(rows):
    """Bed options 里是否已经有选好的床型（任一行选了具体床型和数量）"""
    for r_ in rows or []:
        k = (r_.get("kindSel") or "").strip()
        c = (r_.get("countSel") or "").strip()
        if k and c and not re.search(r"select|choose|please|请选择|^-+|^\W*$", k, re.I) and not re.search(r"select|choose|please|请选择|^-+|^0$", c, re.I):
            return True
    return False


def bed_rows_ok(rows, beds):
    """读回的床型行是否与目标一致；返回 (是否一致, 说明)"""
    if rows is None:
        return False, "没读到床型下拉"
    for idx, (key, q, cm) in enumerate(beds):
        if idx >= len(rows):
            return False, f"缺第 {idx + 1} 行（{BED_TYPES[key]} × {q}）"
        r_ = rows[idx]
        ki = bed_option_index(r_["kindOpts"], key, cm)
        want = r_["kindOpts"][ki] if ki is not None else None
        if want is None or r_["kindSel"] != want or r_["countSel"].strip() != str(q):
            return False, f"第 {idx + 1} 行读回「{r_['kindSel']} × {r_['countSel']}」，目标「{want} × {q}」"
    return True, ""


def show_advanced(pg):
    """点 Show advanced view 展开 Max. number of adults / children / infants"""
    if has_text(pg, r"Hide advanced view"):
        return True
    el = first_visible(pg, [lambda r: r.get_by_text(re.compile(r"^\s*Show advanced view\s*$", re.I)),
                            lambda r: r.get_by_role("button", name=re.compile(r"show advanced view", re.I)),
                            lambda r: r.locator("a, button, span").filter(has_text=re.compile(r"show advanced view", re.I))])
    if el is None:
        return False
    click_el(pg, el, wait=900)
    return has_text(pg, r"Hide advanced view|Max\.? number of")


def press_plus_until_max(pg, key, rx, label):
    """一直点右边的 +，直到变灰/点不动（同亚朵）。返回最终数值"""
    last, same = None, 0
    st = None
    for r_ in roots(pg):
        try:
            st = r_.evaluate(OCC_JS, {"key": key, "rx": rx})
        except Exception:
            continue
        if st and st.get("found"):
            break
    if not st or not st.get("found"):
        expand_if_collapsed(pg, rx)
        pg.wait_for_timeout(500)
        for r_ in roots(pg):
            try:
                st = r_.evaluate(OCC_JS, {"key": key, "rx": rx})
            except Exception:
                continue
            if st and st.get("found"):
                break
    if not st or not st.get("found"):
        return None
    print(f"  {label}：起始值 {st['value'] or '（读不到）'}，开始点 +")
    for i in range(40):
        plus = first_visible(pg, [lambda r: r.locator(f"[data-hz-plus='{key}']")])
        if plus is None or st.get("disabled"):
            break
        try:
            plus.click(timeout=2000)
        except Exception:
            break
        pg.wait_for_timeout(180)
        for r_ in roots(pg):
            try:
                st = r_.evaluate(OCC_JS, {"key": key, "rx": rx})
            except Exception:
                continue
            if st and st.get("found"):
                break
        if st.get("value") == last:
            same += 1
            if same >= 2:
                break
        else:
            same = 0
        last = st.get("value")
    print(f"  {label}：+ 点到头，最终值 {st.get('value') or '（读不到）'}")
    return st.get("value")


def read_edit_values(pg):
    vals = {}
    cn = edit_text_input(pg, "custom name")
    vals["custom"] = cn.input_value().strip() if cn is not None else None
    nr = edit_text_input(pg, "number of rooms")
    vals["count"] = nr.input_value().strip() if nr is not None else None
    vals["rows"] = read_bed_rows(pg)
    return vals


def page_room_total(pg):
    body = ""
    for r_ in roots(pg):
        try:
            body += r_.inner_text("body", timeout=3000) + "\n"
        except Exception:
            pass
    m = re.search(r"Out of\s+(\d+)\s+rooms", body, re.I)
    return int(m.group(1)) if m else None


def click_continue_and_save(pg, anchor):
    """先点 children/infants 下面的 Continue，再点页面上的 Save（有的话）。返回点过的按钮名列表"""
    clicked = []
    arm_dialog(pg)
    ab = None
    try:
        ab = anchor.bounding_box() if anchor is not None else None
    except Exception:
        ab = None
    cands = []
    for r_ in roots(pg):
        try:
            cands += visible(r_.get_by_role("button", name=re.compile(r"^\s*Continue\s*$", re.I)))
        except Exception:
            pass
    if cands:
        pick = cands[-1]
        if ab:
            below = []
            for c_ in cands:
                try:
                    bb = c_.bounding_box()
                    if bb and bb["y"] >= ab["y"] - 5:
                        below.append((bb["y"], c_))
                except Exception:
                    pass
            if below:
                pick = sorted(below, key=lambda x: x[0])[0][1]
        highlight(pick)
        pick.click()
        clicked.append("Continue")
        pg.wait_for_timeout(1500)
    still_here = has_text(pg, r"total number of guests that can stay here|Number of rooms \(of this type\)")
    sv = None
    if still_here or not clicked:
        sv = first_visible(pg, [lambda r: r.locator("input[name=save_room], button[name=save_room]"),
                                lambda r: r.get_by_role("button", name=re.compile(r"^\s*(Save|Save changes)\s*$", re.I))])
    else:
        print("  点 Continue 后页面已跳转，不再找 Save")
    if sv is not None:
        highlight(sv)
        sv.click()
        clicked.append("Save")
    try:
        pg.wait_for_load_state("domcontentloaded", timeout=15000)
    except Exception:
        pass
    pg.wait_for_timeout(3000)
    return clicked


def room_details_edit(context, page):
    rooms_tbl = CONFIG.get("rooms") or []
    if not rooms_tbl:
        note("没有读到匹配值房型表，跳过房型编辑")
        return "已跳过（没有匹配值）"
    if ROOMS_ONLY:
        rooms_tbl = [r_ for r_ in rooms_tbl if r_['code'].upper() in ROOMS_ONLY or r_['bk_room_id'] in ROOMS_ONLY]
        if not rooms_tbl:
            note('--rooms 指定的房型在匹配值里一个都没找到')
            return '已跳过（--rooms 没匹配上）'
    total = sum(r_["count"] for r_ in rooms_tbl)
    print(f"  本次处理 {len(rooms_tbl)} 个房型，房间数量合计 {total}；Custom name 用匹配值的"
          f"{ {'cn': '中文名', 'en': '英文名', 'code': '房型代码'}.get(CUSTOM_NAME_SRC, CUSTOM_NAME_SRC) }")
    plan = []
    for r_ in rooms_tbl:
        beds, bad = parse_beds(r_["bed"])
        name = r_.get(CUSTOM_NAME_SRC) or r_["cn"]
        desc = "、".join(f"{BED_TYPES[k]} × {q}（{cm}cm）" for k, q, cm in beds) or "（无）"
        print(f"    {r_['bk_room_id']} ｜ {r_['code']} ｜ Custom name「{name}」｜ Number of rooms {r_['count']} ｜ 床型 {desc}  ←  {r_['bed']}")
        plan.append((r_, name, beds, bad))
        REPORT.append((f"房型 {r_['bk_room_id']} {r_['code']}", "（后台当前值见运行输出）",
                       f"Custom name「{name}」/ {r_['count']} 间 / {desc} / children+infants 点满"))
    if DRY_RUN:
        print("[仅检查] 不进入 Edit、不修改")
        return "已检查"
    ensure_room_ids(context, page)
    pg = open_via_menu(context, page, r"^\s*Room details\s*$", r"Room details|Room types?|room name", "Property → Room details",
                       menu_rx=r"^\s*Property\s*\d*\s*$")
    list_pg, list_url = pg, pg.url
    on_page = {r_["id"] for r_ in (read_rooms(pg, BK) or [])}
    auto, done, failed = False, 0, []
    for r_, name, beds, bad in plan:
        rid = r_["bk_room_id"]
        print(f"\n  ---- 房型 {rid}（{r_['code']} {r_['cn']} / {r_['en']}）----")
        if not rid or rid not in on_page:
            note(f"房型 {rid or r_['en']} 不在后台房型列表里（或没对应上 BK房型ID），跳过")
            failed.append(rid)
            continue
        if bad or not beds:
            pause(f"房型 {rid} 的床型没法自动判断，这个房型请手动设置，完成后按 Enter")
            failed.append(rid)
            continue
        ep = open_room_edit(context, list_pg, rid, list_url)
        if ep is None:
            pause(f"没能自动点开房型 {rid} 的 Edit，请手动点它的 Edit 进入编辑页，看到 Custom name 后按 Enter")
            ep = context.pages[-1]
        STATE["page"] = ep
        print(f"  编辑页网址：{strip_ses(ep.url)}")
        if not has_text(ep, r"Custom name|Number of rooms"):
            pause("编辑页里没看到 Custom name / Number of rooms，请确认进入了房型编辑页")
        # --- Custom name / Number of rooms
        cn_in = edit_text_input(ep, "custom name")
        nr_in = edit_text_input(ep, "number of rooms")
        if cn_in is None or nr_in is None:
            pause("没找到 Custom name 或 Number of rooms 输入框，请手动填：Custom name「%s」、Number of rooms %s" % (name, r_["count"]))
        else:
            highlight(cn_in)
            if not fill_verified(cn_in, name):
                note(f"Custom name 没有成功填入「{name}」")
            highlight(nr_in)
            if not fill_verified(nr_in, str(r_["count"])):
                note(f"Number of rooms 没有成功填入 {r_['count']}")
            fire_events(cn_in)
            fire_events(nr_in)
            print(f"  已填：Custom name「{cn_in.input_value().strip()}」；Number of rooms {nr_in.input_value().strip()}")
        # --- Bed options（Standard arrangement：床型下拉 + Number of beds 下拉）
        scroll_step(ep, 500)
        ep.wait_for_timeout(400)
        pre_rows = read_bed_rows(ep)
        if beds_prefilled(pre_rows):
            KEEP_BED[rid] = True
            print(f"  ✔ 后台已有填好的床型：{[(x['kindSel'], x['countSel']) for x in pre_rows]}，不修改、不核对床型（只改名等其它项）")
            rows = pre_rows
        else:
            KEEP_BED[rid] = False
            for b_ in bad:
                note(f"{r_['code']} 床型无法识别：{b_}")
            rows = set_bed_rows(ep, beds)
        if KEEP_BED.get(rid):
            pass
        elif rows is None:
            pause("没找到 Bed options 里的床型下拉，请手动按匹配值设置床型：" + "、".join(f"{BED_TYPES[k]}×{q}" for k, q, _ in beds))
        else:
            for idx, (k, q, cm) in enumerate(beds):
                if idx < len(rows):
                    print(f"  床型第 {idx + 1} 行：目标 {BED_TYPES[k]} × {q}；页面现在「{rows[idx]['kindSel']} × {rows[idx]['countSel']}」")
            ok_b, why = bed_rows_ok(rows, beds)
            if not ok_b:
                note(f"房型 {rid} 床型没选对：{why}")
                pause(f"房型 {rid} 的床型没自动选对（{why}），请在浏览器里手动选好：" + "、".join(f"{BED_TYPES[k]}×{q}" for k, q, _ in beds))
        # --- 总人数（只读）+ Show advanced view → Children / Infants 点到变灰
        scroll_step(ep, 700)
        ep.wait_for_timeout(400)
        tg = None
        for r2 in roots(ep):
            try:
                tg = r2.evaluate(OCC_JS, {"key": "total", "rx": r"^total number of guests"})
            except Exception:
                continue
            if tg and tg.get("found"):
                break
        if tg and tg.get("found"):
            print(f"  Total number of guests 现在是 {tg.get('value') or '（读不到）'}（匹配值入住人数 {r_['adults'] if r_['adults'] is not None else '（新版数据没有）'}；脚本不改这一项）")
            if r_["adults"] is not None and str(tg.get("value")) != str(r_["adults"]):
                note(f"房型 {rid}：Total number of guests = {tg.get('value')}，匹配值入住人数 = {r_['adults']}，如需一致请手动改")
        if not show_advanced(ep):
            pause("没能点开 Show advanced view，请手动点开（看到 Max. number of children 后）按 Enter")
        ch = press_plus_until_max(ep, "children", r"^max\.? number of children", "Max. number of children")
        inf = press_plus_until_max(ep, "infants", r"^max\.? number of infants", "Max. number of infants")
        if ch is None:
            note(f"房型 {rid}：没找到 Max. number of children 的 + 按钮，请手动点到变灰")
        if inf is None:
            note(f"房型 {rid}：没找到 Max. number of infants 的 + 按钮，请手动点到变灰")
        anchor = first_visible(ep, [lambda r: r.locator("[data-hz-plus='infants']")])
        # --- 保存前让你看
        if not auto:
            print("\n  >>> 浏览器里这个房型已填好（Custom name、Number of rooms、Bed options、Children/Infants），请看一眼。")
            if not ask(f"确认保存房型 {rid}（点 Continue / Save）?"):
                print("  已跳过保存这个房型")
                failed.append(rid)
                if ep is not list_pg:
                    try:
                        ep.close()
                    except Exception:
                        pass
                continue
            if rid == plan[0][0]["bk_room_id"] and len(plan) > 1 and not auto:
                auto = ask("其余房型是否不再逐个确认、填好直接保存?")
        clicked = click_continue_and_save(ep, anchor)
        print(f"  已点：{' → '.join(clicked) if clicked else '（没找到 Continue / Save，请手动点）'}")
        if not clicked:
            pause("没找到 Continue / Save，请手动点保存")
        msgs = []
        for r2 in roots(ep):
            try:
                msgs += r2.evaluate("() => [...document.querySelectorAll('[role=alert],[class*=error i],[class*=alert i],[class*=invalid i],[class*=success i]')]"
                                    ".filter(e => e.offsetParent && e.innerText.trim()).map(e => e.innerText.trim().replace(/\\s+/g, ' ').slice(0, 160)).slice(0, 3)")
            except Exception:
                pass
        for r2 in roots(ep):
            try:
                bad_f = r2.evaluate("() => [...document.querySelectorAll('input,select,textarea')].filter(e => e.offsetParent && (e.getAttribute('aria-invalid') === 'true' || /error|invalid/i.test(e.className || '') || (e.willValidate && !e.checkValidity())))"
                                    ".map(e => (e.name || e.id || e.getAttribute('aria-label') || e.tagName) + '=' + (e.value || '（空）')).slice(0, 8)")
                if bad_f:
                    print(f"  保存后被标记为不合格的输入框：{bad_f}")
                    break
            except Exception:
                pass
        msgs = [m_ for m_ in dict.fromkeys(msgs) if not re.search(r"forgot to add a photo", m_, re.I)]
        for m_ in msgs[:4]:
            print(f"  保存后页面提示：{m_}")
        errs = [m_ for m_ in msgs if re.search(r"please|required|invalid|error|must|cannot|can't", m_, re.I)]
        if errs:
            note(f"房型 {rid} 保存时页面报错：{errs[0][:120]}")
            pause(f"房型 {rid} 保存没成功（{errs[0][:80]}），请在浏览器里手动改好并点 Continue，完成后按 Enter")
        if ep is not list_pg:
            try:
                ep.close()
            except Exception:
                pass
        # --- 读回核对
        chk = open_room_edit(context, list_pg, rid, list_url)
        if chk is None:
            note(f"房型 {rid} 保存后没能重新打开 Edit 读回核对，请到后台核对")
            failed.append(rid)
            continue
        got = read_edit_values(chk)
        if got.get("custom") != name or got.get("count") != str(r_["count"]):
            print("  读回和目标不一致，等几秒后重新打开再读一次 …")
            if chk is not list_pg:
                try:
                    chk.close()
                except Exception:
                    pass
            chk.wait_for_timeout(4000) if not chk.is_closed() else None
            chk2 = open_room_edit(context, list_pg, rid, list_url)
            if chk2 is not None:
                chk = chk2
                got = read_edit_values(chk)
        ok = True
        if got.get("custom") != name:
            ok = False
            note(f"房型 {rid} 读回 Custom name「{got.get('custom')}」≠ 目标「{name}」")
        if got.get("count") != str(r_["count"]):
            ok = False
            note(f"房型 {rid} 读回 Number of rooms「{got.get('count')}」≠ 目标 {r_['count']}")
        ok_b, why = (True, "") if KEEP_BED.get(rid) else bed_rows_ok(got.get("rows"), beds)
        if not ok_b:
            ok = False
            note(f"房型 {rid} 读回床型有差异：{why}（床型没保存上是之前亚朵遇到过的后台问题）")
        print(f"  读回：Custom name「{got.get('custom')}」；Number of rooms {got.get('count')}；床型 "
              f"{[(x['kindSel'], x['countSel']) for x in (got.get('rows') or [])]}")
        print("  ✔ 读回核对通过" if ok else "  ✘ 读回核对有差异（见上面的提示）")
        if ok:
            done += 1
        else:
            failed.append(rid)
        if chk is not list_pg:
            try:
                chk.close()
            except Exception:
                pass
    return f"{done}/{len(plan)} 个房型读回核对通过" + (f"；需处理：{', '.join(failed)}" if failed else "")



# ================= 第 12 步：Internal → Room details（Local room name / Type of bedding 检查 → Save） =================
INT_ROWS_JS = "(a) => {" + HZ_COMMON_JS + r"""
  const norm = s => (s || '').replace(/\s+/g, ' ').trim();
  document.querySelectorAll('[data-hz-rm-row]').forEach(e => e.removeAttribute('data-hz-rm-row'));
  const all = allEls(); const hits = [];
  for (const r of a.rooms) {
    const idrx = new RegExp('(^|\\D)' + r.id + '(\\D|$)');
    let el = all.find(e => { const t = own(e); return t && t.length < 120 && idrx.test(t); });
    if (!el) el = all.find(e => { const t = norm(own(e)).toLowerCase(); return t && (t === (r.en || '').toLowerCase() || t === r.cn); });
    if (el) hits.push({id: r.id, el});
  }
  if (!hits.length) return {found: false};
  for (const h of hits) {
    let row = h.el.closest('tr');
    if (!row) {
      row = h.el;
      while (row.parentElement && row.parentElement !== document.body) {
        if (hits.some(o => o.id !== h.id && row.parentElement.contains(o.el))) break;
        row = row.parentElement;
      }
    }
    row.setAttribute('data-hz-rm-row', h.id);
  }
  return {found: true, ids: hits.map(h => h.id)};
}"""

INT_BED_JS = "(a) => {" + HZ_COMMON_JS + r"""
  document.querySelectorAll('[data-hz-ibed]').forEach(e => e.removeAttribute('data-hz-ibed'));
  const out = {found: false, mode: '', fields: {}};
  const els = [...document.querySelectorAll('input[name], select[name]')].filter(e => e.type !== 'hidden');
  const byCfg = {};
  for (const e of els) { const m = /^c(\d+)_t([1-7])$/.exec(e.name); if (m) (byCfg[m[1]] = byCfg[m[1]] || {})['t' + m[2]] = e; }
  const cfgs = Object.keys(byCfg).sort((x, y) => x - y);
  if (cfgs.length) {
    const f = byCfg[cfgs[0]];
    for (const k in f) { f[k].setAttribute('data-hz-ibed', k); out.fields[k] = {tag: f[k].tagName, name: f[k].name, value: f[k].value, shown: vis(f[k])}; }
    out.found = true; out.mode = 'name'; return out;
  }
  const L = {t1: /\bsingle bed\b/i, t2: /^double bed\b/i, t6: /\blarge( double)? bed\b|\bking size\b/i, t3: /extra.?large/i,
             t4: /\bbunk\b/i, t5: /\bsofa\b/i, t7: /\bfuton\b/i};
  const all = allEls();
  for (const k in L) {
    const lb = all.find(e => { const t = own(e); return t && t.length < 90 && L[k].test(t) && !(k === 't6' && /extra/i.test(t)); });
    if (!lb) continue;
    let c = lb;
    for (let i = 0; i < 5 && c.parentElement; i++) {
      c = c.parentElement;
      const inp = [...c.querySelectorAll('input, select')].filter(e => e.type !== 'hidden' && e.type !== 'checkbox' && e.type !== 'radio');
      if (inp.length === 1) { inp[0].setAttribute('data-hz-ibed', k); out.fields[k] = {tag: inp[0].tagName, name: inp[0].name, value: inp[0].value, shown: vis(inp[0])}; break; }
      if (inp.length > 1) break;
    }
  }
  out.found = Object.keys(out.fields).length > 0; out.mode = 'label';
  return out;
}"""


def read_int_beds(pg):
    for r_ in roots(pg):
        try:
            x = r_.evaluate(INT_BED_JS, {})
        except Exception:
            continue
        if x and x.get("found"):
            return x
    return None


def open_internal_edit(context, pg, room, list_url):
    """Internal → Room details 列表里找到该房型那一行 → 点 Edit；返回编辑页（失败返回 None）"""
    rid = room["bk_room_id"]
    if list_url:
        try:
            pg.goto(list_url)
            pg.wait_for_load_state("domcontentloaded")
        except Exception:
            pass
        pg.wait_for_timeout(1500)
    payload = {"rooms": [{"id": q_["bk_room_id"], "en": q_["en"], "cn": q_["cn"]} for q_ in (CONFIG.get("rooms") or [room])]}
    found = False
    for _ in range(20):
        for r_ in roots(pg):
            try:
                x = r_.evaluate(INT_ROWS_JS, payload)
            except Exception:
                continue
            if x and x.get("found") and rid in x.get("ids", []):
                found = True
                break
        if found:
            break
        pg.wait_for_timeout(500)
    if not found:
        return None
    act = edit_actions(pg, rid)
    if act and not act["hasEdit"] and act["hasChev"]:
        room_tag_actions(pg, rid)
        chev = first_visible(pg, [lambda r: r.locator("[data-hz-rm-act='chev']")])
        if chev is not None:
            click_el(pg, chev, wait=800)
            act = edit_actions(pg, rid)
    edit = first_visible(pg, [lambda r: r.locator("[data-hz-rm-edit='1']")]) if act and act["hasEdit"] else None
    if edit is None:
        print(f"  这一行上能点的按钮文字有：{(act or {}).get('labels')}")
        return None
    new = click_maybe_popup(context, pg, edit, wait=2500)
    new.wait_for_timeout(1500)
    arm_dialog(new)
    return new


def edit_page_heading(pg):
    """读 “Edit room: xxx” 标题里的房型名"""
    for r_ in roots(pg):
        try:
            body = r_.inner_text("body", timeout=3000)
        except Exception:
            continue
        m = re.search(r"Edit room:\s*([^\n]+)", body)
        if m:
            return m.group(1).strip()
    return None


def heading_matches(pg, room):
    h_ = edit_page_heading(pg)
    if h_ is None:
        return None, None
    return h_.lower() == (room["en"] or "").strip().lower(), h_


def set_int_field(ep, k, info, val):
    loc = first_visible(ep, [lambda r: r.locator(f"[data-hz-ibed='{k}']")])
    try:
        if loc is None:
            ep.locator(f"[data-hz-ibed='{k}']").first.evaluate(
                "(e, v) => { e.value = v; e.dispatchEvent(new Event('input', {bubbles: true})); e.dispatchEvent(new Event('change', {bubbles: true})); }", val)
            return True
        highlight(loc)
        if info["tag"] == "SELECT":
            try:
                loc.select_option(label=val, timeout=3000)
            except Exception:
                loc.select_option(value=val, timeout=3000)
        else:
            fill_verified(loc, val)
        fire_events(loc)
        return True
    except Exception as e:
        note(f"填 {BED_TYPES.get(k, k)} = {val} 失败：{(str(e).splitlines() or [''])[0][:90]}")
        return False


def internal_room_details(context, page):
    rooms_tbl = CONFIG.get("rooms") or []
    if ROOMS_ONLY:
        rooms_tbl = [r_ for r_ in rooms_tbl if r_['code'].upper() in ROOMS_ONLY or r_['bk_room_id'] in ROOMS_ONLY]
    if not rooms_tbl:
        note("没有可处理的房型（匹配值为空，或 --rooms 没匹配上）")
        return "已跳过"
    plan = []
    for r_ in rooms_tbl:
        beds, bad = parse_beds(r_["bed"])
        desc = "、".join(f"{BED_TYPES[k]} × {q}" for k, q, cm in beds) or "（无）"
        print(f"    {r_['bk_room_id']} ｜ {r_['code']} ｜ Local room name 目标「{r_['cn']}」｜ Type of bedding 目标 {desc}")
        plan.append((r_, beds, bad))
        REPORT.append((f"Internal 房型 {r_['bk_room_id']} {r_['code']}", "（运行输出里有后台当前值）",
                       f"Local room name「{r_['cn']}」为空才填 / Type of bedding {desc}（全空才填）/ Save"))
    if DRY_RUN:
        print("[仅检查] 不进入 Edit、不修改")
        return "已检查"
    ensure_room_ids(context, page)
    page = open_page(page, "general_info")      # 先回到干净页面，避免点到 Property 菜单里的同名链接
    pg = open_via_menu(context, page, r"^\s*(Internal )?room details\s*$", r"Local room name|Room details|Internal room|Bookable|Add new room|De-activated rooms|de-activated rooms", "Internal → Room details")
    list_pg, list_url = pg, pg.url
    auto, done, failed = False, 0, []
    for r_, beds, bad in plan:
        rid = r_["bk_room_id"]
        print(f"\n  ---- Internal 房型 {rid}（{r_['code']} {r_['cn']} / {r_['en']}）----")
        if not rid:
            note(f"房型「{r_['en']}」没有 BK房型ID，Internal 编辑跳过，请手动处理")
            failed.append(r_["en"])
            continue
        ep = open_internal_edit(context, list_pg, r_, list_url)
        if ep is None:
            pause(f"没能自动点开房型 {rid} 的 Edit，请手动点它的 Edit 进入编辑页（看到 Local room name 后）按 Enter")
            ep = context.pages[-1]
        STATE["page"] = ep
        print(f"  编辑页网址：{strip_ses(ep.url)}")
        same, hd = heading_matches(ep, r_)
        print(f"  编辑页标题：Edit room: {hd}")
        if same is False:
            note(f"房型 {rid} 点开的编辑页是「{hd}」，不是「{r_['en']}」，已跳过、不保存（避免改错房型）")
            failed.append(rid)
            continue
        # --- Local room name
        ln = edit_text_input(ep, "local room name")
        if ln is None:
            pause(f"没找到 Local room name 输入框，请手动填写「{r_['cn']}」（语言选 Chinese）后按 Enter")
        else:
            highlight(ln)
            cur = (ln.input_value() or "").strip()
            lang = local_lang_select(ep)
            if lang is not None:
                try:
                    cur_lang = lang.evaluate("e => e.options[e.selectedIndex] ? e.options[e.selectedIndex].textContent.trim() : ''")
                    print(f"  Local room name 语言下拉当前：{cur_lang}")
                    if not re.search(r"chinese|中文", cur_lang, re.I):
                        try:
                            lang.select_option(label=re.compile(r"chinese", re.I), timeout=3000)
                        except Exception:
                            opts = lang.evaluate("e => [...e.options].map(o => o.textContent.trim())")
                            idx_ = next((i for i, t in enumerate(opts) if re.search(r"chinese|中文", t, re.I)), None)
                            if idx_ is not None:
                                lang.select_option(index=idx_, timeout=3000)
                        fire_events(lang)
                        print("  已把语言改成 Chinese")
                except Exception:
                    pass
            if cur == r_["cn"]:
                print(f"  Local room name 已经是表格值「{cur}」，不改")
            else:
                print(f"  Local room name 现在是「{cur or '（空）'}」，按表格改为「{r_['cn']}」")
                if not fill_verified(ln, r_["cn"]):
                    note(f"房型 {rid} Local room name 没成功填入「{r_['cn']}」")
                fire_events(ln)
                print(f"  填完读回输入框：「{(ln.input_value() or '').strip()}」")
        # --- Type of bedding
        scroll_step(ep, 500)
        ep.wait_for_timeout(400)
        bf = read_int_beds(ep)
        KEEP_BED[rid] = False
        if bf is None:
            print("  没找到 Type of bedding 的床型输入框：这个房型按只改名处理（床型请到后台自行核对）")
            KEEP_BED[rid] = True
        else:
            print(f"  Type of bedding 输入框识别方式：{'按字段名 c1_t*' if bf['mode'] == 'name' else '按文字标签'}")
            want = {k: str(q) for k, q, _ in beds}
            cur_beds = {k: (v["value"] or "").strip() for k, v in bf["fields"].items()}
            cur_nz = {k: v for k, v in cur_beds.items() if v not in ("", "0")}
            print(f"  Type of bedding 现在：{ {BED_TYPES.get(k, k): v for k, v in cur_nz.items()} or '（全空）' }；目标（表格）：{ {BED_TYPES[k]: v for k, v in want.items()} }")
            if cur_nz:
                KEEP_BED[rid] = True
                print("  ✔ 后台已有填好的床型，不修改、不核对（只改名）")
            elif cur_nz == want:
                print("  已和表格一致，不改")
            else:
                for b_ in bad:
                    note(f"{r_['code']} 床型无法识别：{b_}")
                for k, v in want.items():
                    if k not in bf["fields"]:
                        note(f"房型 {rid} 页面上没有 {BED_TYPES[k]} 的输入框")
                for k, info in bf["fields"].items():
                    target = want.get(k, "0")
                    curv = cur_beds.get(k, "")
                    if curv == target or (target == "0" and curv in ("", "0")):
                        continue
                    set_int_field(ep, k, info, target)
                after = read_int_beds(ep)
                if after:
                    got_nz = {k: (v["value"] or "").strip() for k, v in after["fields"].items() if (v["value"] or "").strip() not in ("", "0")}
                    print("  保存前实际字段值：", {BED_TYPES.get(k, k): v for k, v in got_nz.items()})
                    if got_nz != want:
                        note(f"房型 {rid} 床型没填成表格值：现在 { {BED_TYPES.get(k, k): v for k, v in got_nz.items()} }")
        # --- 保存前让你看（只第一个房型）
        if not auto:
            print("\n  >>> 浏览器里这个房型已检查/填好，请看一眼。")
            if not ask(f"确认保存房型 {rid}（往下点 Save）?"):
                print("  已跳过保存这个房型")
                failed.append(rid)
                continue
            if rid == plan[0][0]["bk_room_id"] and len(plan) > 1:
                auto = ask("其余房型是否不再逐个确认、检查完直接保存?")
        # --- 往下点 Save
        sv = find_scrolling(ep, [lambda r: r.locator("input[name=save_room], button[name=save_room]"),
                                 lambda r: r.get_by_role("button", name=re.compile(r"^\s*(Save|Save changes)\s*$", re.I)),
                                 lambda r: r.locator("input[type=submit][value*=Save i]")], rounds=14)
        if sv is None:
            pause("往下没找到 Save，请手动点 Save，完成后按 Enter")
        else:
            highlight(sv)
            arm_dialog(ep)
            sv.click()
            try:
                ep.wait_for_load_state("domcontentloaded", timeout=15000)
            except Exception:
                pass
            ep.wait_for_timeout(3000)
            print("  已点 Save")
        msgs = []
        for r2 in roots(ep):
            try:
                msgs += r2.evaluate("() => [...document.querySelectorAll('[role=alert],[class*=error i],[class*=invalid i],[class*=success i]')]"
                                    ".filter(e => e.offsetParent && e.innerText.trim()).map(e => e.innerText.trim().replace(/\\s+/g, ' ').slice(0, 160)).slice(0, 3)")
            except Exception:
                pass
        for m_ in list(dict.fromkeys(msgs))[:4]:
            print(f"  保存后页面提示：{m_}")
        if ep is not list_pg:
            try:
                ep.close()
            except Exception:
                pass
        # --- 读回核对（只提示，不判失败：Local room name 在列表页读可能是 None，所以重新打开编辑页读）
        chk = open_internal_edit(context, list_pg, r_, list_url)
        if chk is None:
            note(f"房型 {rid} 保存后没能重新打开 Edit 读回，请到后台核对")
            failed.append(rid)
            continue
        same2, hd2 = heading_matches(chk, r_)
        if same2 is False:
            note(f"房型 {rid} 读回时点开的是「{hd2}」，不是「{r_['en']}」，读回结果不可信，请到后台核对")
            failed.append(rid)
            continue
        ln2 = edit_text_input(chk, "local room name")
        lv = (ln2.input_value() or "").strip() if ln2 is not None else None
        bf2 = read_int_beds(chk)
        bv = {k: (v["value"] or "").strip() for k, v in (bf2 or {"fields": {}})["fields"].items() if (v["value"] or "").strip() not in ("", "0")}
        want = {k: str(q) for k, q, _ in beds}
        print(f"  读回（Edit room: {hd2}）：Local room name「{lv}」；Type of bedding { {BED_TYPES.get(k, k): v for k, v in bv.items()} }")
        keep = KEEP_BED.get(rid)
        ok = (lv == r_["cn"]) and (keep or bv == want)
        if lv != r_["cn"]:
            note(f"房型 {rid} 读回 Local room name「{lv}」≠ 表格「{r_['cn']}」")
        if bv != want and not keep:
            note(f"房型 {rid} 读回床型 { {BED_TYPES.get(k, k): v for k, v in bv.items()} } ≠ 表格 { {BED_TYPES[k]: v for k, v in want.items()} }")
        print("  ✔ 读回核对通过" if ok else "  ✘ 读回核对有差异（见上面的提示）")
        if ok:
            done += 1
        else:
            failed.append(rid)
        if chk is not list_pg:
            try:
                chk.close()
            except Exception:
                pass
    return f"{done}/{len(plan)} 个房型读回核对通过" + (f"；需处理：{', '.join(failed)}" if failed else "")



# ================= 第 13 步：Room amenities（按亚朵：每项的 All rooms） =================
AMENITIES = [("Trash can", r"^trash ?can"), ("Air-conditioning", r"^air.?condition"), ("Toilet paper", r"^toilet paper"),
             ("Shampoo", r"^shampoo"), ("Conditioner", r"^conditioner"), ("Slippers", r"^slippers?")]

AMEN_JS = "(a) => {" + HZ_COMMON_JS + r"""
  const norm = s => (s || '').replace(/\s+/g, ' ').trim();
  document.querySelectorAll('[data-hz-am]').forEach(e => e.removeAttribute('data-hz-am'));
  const all = allEls(); const res = [];
  const nameOf = (e, rx) => { const t = norm(own(e)); return t && t.length < 60 && new RegExp(rx, 'i').test(t); };
  for (const it of a.items) {
    const lb = all.find(e => nameOf(e, it.rx));
    if (!lb) { res.push({key: it.key, found: false}); continue; }
    let row = lb, ctrl = null;
    for (let i = 0; i < 7 && row.parentElement; i++) {
      row = row.parentElement;
      const cs = [...row.querySelectorAll('*')].filter(e => vis(e) && /^all rooms$/i.test(norm(own(e))));
      if (!cs.length) continue;
      const others = a.items.some(o => o.key !== it.key && [...row.querySelectorAll('*')].some(e => vis(e) && nameOf(e, o.rx)));
      if (others) break;
      ctrl = cs[0]; break;
    }
    if (!ctrl) { res.push({key: it.key, found: true, ctrl: false}); continue; }
    const click = ctrl.closest('button, label, [role=button], a') || ctrl;
    click.setAttribute('data-hz-am', it.key);
    click.scrollIntoView({block: 'center'});
    let state = 'unknown', why = '';
    const chain = []; let e = ctrl;
    for (let i = 0; i < 4 && e && e !== row.parentElement; i++, e = e.parentElement) chain.push(e);
    for (const c of chain) {
      for (const at of ['aria-checked', 'aria-pressed', 'aria-selected', 'aria-current']) {
        const v = c.getAttribute(at);
        if (v === 'true') { state = 'on'; why = at; } else if (v === 'false' && state === 'unknown') { state = 'off'; why = at; }
      }
      if (state === 'on') break;
      const cls = typeof c.className === 'string' ? c.className : '';
      if (/(^|[\s_-])(active|selected|checked)([\s_-]|$)/i.test(cls)) { state = 'on'; why = 'class ' + cls; break; }
    }
    if (state === 'unknown') {
      const inp = ctrl.querySelector('input[type=checkbox],input[type=radio]') || (ctrl.closest('label') && ctrl.closest('label').querySelector('input'))
        || (click.parentElement && click.parentElement.querySelector('input[type=checkbox],input[type=radio]'));
      if (inp) { state = inp.checked ? 'on' : 'off'; why = 'input.checked'; }
    }
    if (state === 'unknown') {
      const sibs = [...row.querySelectorAll('*')].filter(e => vis(e) && /^(some rooms|no rooms|none|select rooms)$/i.test(norm(own(e))))
        .map(e => e.closest('button, label, [role=button], a') || e);
      if (sibs.length) {
        const bg = x => getComputedStyle(x).backgroundColor + '|' + getComputedStyle(x).color + '|' + getComputedStyle(x).fontWeight;
        const mine = bg(click);
        if (sibs.every(x => bg(x) !== mine)) { state = 'on'; why = 'style differs from siblings'; }
        else if (sibs.every(x => bg(x) === mine)) { state = 'off'; why = 'style same as siblings'; }
      }
    }
    res.push({key: it.key, found: true, ctrl: true, state, why, html: (click.parentElement || click).outerHTML.replace(/\s+/g, ' ').slice(0, 320)});
  }
  return {items: res};
}"""


def read_amenities(pg):
    payload = {"items": [{"key": k, "rx": rx} for k, rx in AMENITIES]}
    best = None
    for r_ in roots(pg):
        try:
            x = r_.evaluate(AMEN_JS, payload)
        except Exception:
            continue
        if x and any(i_.get("found") for i_ in x["items"]):
            if best is None or sum(1 for i_ in x["items"] if i_.get("found")) > sum(1 for i_ in best["items"] if i_.get("found")):
                best = x
    return best["items"] if best else None


def at_amenities(pg):
    return has_text(pg, r"Room amenities") and has_text(pg, r"Trash can|Air.?conditioning|Slippers|Shampoo")


def find_link_wait(pg, rx, secs=3.0):
    r_ = re.compile(rx, re.I)
    t = 0.0
    while True:
        got = first_visible(pg, [lambda r: r.get_by_role("link", name=r_), lambda r: r.get_by_text(r_),
                                 lambda r: r.locator("a").filter(has_text=r_)])
        if got is not None or t >= secs:
            return got
        pg.wait_for_timeout(400)
        t += 0.4


def try_open_link(context, pg, link_rx, menu_rx=None):
    link = find_link_wait(pg, link_rx, 1.2)
    if link is None and menu_rx:
        scroll_step(pg, -5000)
        pg.wait_for_timeout(300)
        menu = first_visible(pg, [lambda r: r.get_by_text(re.compile(menu_rx))])
        if menu is not None:
            click_el(pg, menu, wait=900)
            link = find_link_wait(pg, link_rx, 3.0)
    if link is None:
        return None
    new = click_maybe_popup(context, pg, link, wait=2500)
    new.wait_for_timeout(1500)
    return new


def open_room_amenities(context, page):
    try:
        if page.is_closed():
            page = context.pages[-1]
    except Exception:
        pass
    if at_amenities(page):
        print("  当前页面已经是 Room amenities，直接使用")
        return page
    prop = r"^\s*Property\s*\d*\s*$"
    print("  当前页面不是 Room amenities，开始找入口 …")
    attempts = [("当前页面上的 Room amenities 链接", r"^\s*Room amenities\s*$", None),
                ("Property 菜单 → Room amenities", r"^\s*Room amenities\s*$", prop),
                ("Property 菜单 → Facilities & services → Room amenities", r"^\s*Facilities\s*(&|and)\s*services\s*$", prop)]
    for what, rx, menu in attempts:
        pg = try_open_link(context, page, rx, menu)
        if pg is None:
            continue
        STATE["page"] = pg
        if at_amenities(pg):
            print(f"  ✔ 通过「{what}」进入 Room amenities")
            return pg
        sub = try_open_link(context, pg, r"^\s*Room amenities\s*$", None)
        if sub is not None and at_amenities(sub):
            STATE["page"] = sub
            print(f"  ✔ 通过「{what}」→ Room amenities 进入")
            return sub
        page = pg
    # 最后：Property → Room details 页上找 Room amenities
    pg = try_open_link(context, page, r"^\s*Room details\s*$", prop)
    if pg is not None:
        STATE["page"] = pg
        for rx in (r"^\s*Room amenities\s*$", r"Room amenities"):
            sub = try_open_link(context, pg, rx, None)
            if sub is not None:
                STATE["page"] = sub
                if at_amenities(sub):
                    print("  ✔ 通过 Property → Room details → Room amenities 进入")
                    return sub
        if at_amenities(pg):
            return pg
    pause("没能自动找到 Room amenities 页面：请手动打开 Room amenities（能看到 Trash can、Air-conditioning 等行），然后按 Enter")
    pg = context.pages[-1]
    STATE["page"] = pg
    return pg


def room_amenities(context, page):
    pg = open_room_amenities(context, page)
    print(f"  页面网址：{strip_ses(pg.url)}")
    items = None
    for _ in range(10):
        items = read_amenities(pg)
        if items and all(i_.get("found") for i_ in items):
            break
        pg.wait_for_timeout(600)
    if not items:
        pause("页面上没读到 Room amenities 的设施行，请手动检查六项（Trash can、Air-conditioning、Toilet paper、Shampoo、Conditioner、Slippers）是否都选了 All rooms")
        return "手动处理"
    off, unknown = [], []
    for i_ in items:
        if not i_.get("found"):
            note(f"页面上没找到设施「{i_['key']}」")
            continue
        if not i_.get("ctrl"):
            note(f"设施「{i_['key']}」那一行没找到 All rooms 控件")
            continue
        st = i_["state"]
        print(f"  {i_['key']}：All rooms {'已选 ✔' if st == 'on' else '没选 ✘' if st == 'off' else '判断不出'}"
              + (f"（依据：{i_['why']}）" if i_.get("why") else ""))
        REPORT.append((f"Room amenities · {i_['key']}", {"on": "All rooms 已选", "off": "未选", "unknown": "判断不出"}[st],
                       "无需修改" if st == "on" else "点 All rooms" if st == "off" else "请人工核对"))
        if st == "off":
            off.append(i_["key"])
        elif st == "unknown":
            unknown.append(i_)
    for i_ in unknown:
        print(f"    {i_['key']} 该控件的页面代码：{i_.get('html')}")
        note(f"设施「{i_['key']}」判断不出 All rooms 是否已选（脚本没有点它），请肉眼核对；页面代码已打印，发我可以校准")
    if not off:
        print("  ✔ 能判断的设施都已选 All rooms，无需修改" if not unknown else "  能判断的设施都已选，剩下的请人工核对")
        return "已检查（无需修改）" if not unknown else "已检查（部分需人工核对）"
    if DRY_RUN:
        print(f"[仅检查] 正式运行时会点这几项的 All rooms：{', '.join(off)}")
        return "已检查"
    for k in off:
        el = first_visible(pg, [lambda r: r.locator(f"[data-hz-am='{k}']")])
        if el is None:
            note(f"没定位到「{k}」的 All rooms，请手动点")
            continue
        click_el(pg, el, wait=500)
        print(f"  已点：{k} → All rooms")
    again = read_amenities(pg) or []
    for i_ in again:
        if i_["key"] in off and i_.get("state") == "off":
            note(f"点过「{i_['key']}」的 All rooms，但看起来仍是未选")
    result = save(pg, "Room amenities（All rooms）")
    pg.wait_for_timeout(2000)
    try:
        pg.reload()
        pg.wait_for_load_state("domcontentloaded")
    except Exception:
        pass
    pg.wait_for_timeout(2500)
    final = read_amenities(pg) or []
    bad = [i_["key"] for i_ in final if i_.get("found") and i_.get("state") == "off"]
    if bad:
        note(f"保存并刷新后，这些设施仍显示未选 All rooms：{', '.join(bad)}")
    else:
        print("  ✔ 保存并刷新后，没有未选的设施")
    return result


# ================= 第 14 步：Rate plans → BNRNBF / BNRBF2 展开，核对 Room types =================
RP_ROOMS_JS = "(a) => {" + HZ_COMMON_JS + r"""
  const norm = s => (s || '').replace(/\s+/g, ' ').trim();
  const all = allEls();
  const ids = all.filter(e => /^ID\s*\d{5,}$/i.test(own(e))).sort((x, y) => x.getBoundingClientRect().top - y.getBoundingClientRect().top);
  const k = ids.findIndex(e => own(e).replace(/\D/g, '') === a.id);
  if (k < 0) return {found: false};
  let row = ids[k];
  while (row.parentElement && row.parentElement !== document.body) {
    if (ids.filter(o => row.parentElement.contains(o)).length > 1) break;
    row = row.parentElement;
  }
  const hd = [...row.querySelectorAll('*')].find(e => vis(e) && /^room types?$/i.test(norm(own(e))));
  if (!hd) return {found: true, expanded: false};
  const hb = hd.getBoundingClientRect().bottom;
  let items = [...row.querySelectorAll('li')].filter(e => vis(e) && e.getBoundingClientRect().top >= hb - 2).map(e => norm(e.innerText)).filter(Boolean);
  if (!items.length) {
    const lines = (row.innerText || '').split('\n').map(norm).filter(Boolean);
    const j = lines.findIndex(t => /^room types?$/i.test(t));
    items = lines.slice(j + 1, j + 15);
  }
  return {found: true, expanded: true, items};
}"""


def rp_room_types(pg, pid):
    for r_ in roots(pg):
        try:
            x = r_.evaluate(RP_ROOMS_JS, {"id": pid})
        except Exception:
            continue
        if x and x.get("found"):
            return x
    return None


def rate_plan_rooms_check(context, page):
    """最后一步：只把 BNRNBF / BNRBF2 左边的小箭头点开，Room types 是否齐全由人工看"""
    rooms = CONFIG.get("rooms") or []
    wanted = [("BNRNBF", sorted({r_["bnrnbf"] for r_ in rooms if r_.get("bnrnbf")})),
              ("BNRBF2", sorted({r_["bnrbf2"] for r_ in rooms if r_.get("bnrbf2")}))]
    pg = open_via_menu(context, page, r"^\s*Rate plans\s*$", r"Add new rate plan|Rate plans", "Rates & Availability → Rate plans",
                       menu_rx=r"^\s*Rates\s*&\s*Availability\s*$")
    plans = read_rate_plans(pg) or []
    for label, ids in wanted:
        for pid in ids:
            if not any(p_["id"] == pid for p_ in plans):
                print(f"  页面上没找到 {label}（ID {pid}），请自己看一下")
                continue
            info = rp_room_types(pg, pid)
            if info and info.get("expanded"):
                print(f"  {label}（ID {pid}）已经是展开状态")
                continue
            act = rp_tag_actions(pg, pid)
            chev = first_visible(pg, [lambda r: r.locator("[data-hz-rp-act='chev']")]) if act and act.get("hasChev") else None
            if chev is None:
                print(f"  没找到 {label}（ID {pid}）左边的小箭头，请自己点开")
                continue
            click_el(pg, chev, wait=1200)
            print(f"  已点开 {label}（ID {pid}）的小箭头")
    print("\n  >>> 请在浏览器里自己核对：BNRNBF、BNRBF2 的 Room types 下是否都是 %d 个房型。" % len(rooms))
    return "已点开小箭头，Room types 请人工核对"


# ================= 主流程 =================
def set_runtime_config(h):
    global CONFIG, BK, CS_DETAILS
    CONFIG, BK = h, h["bk_id"]
    CS_DETAILS = f"https://cs.booking.com/desktop/hotel/details/?hotel_id={BK}"


def reset_hotel_state():
    REPORT.clear()
    MANUAL.clear()
    SUMMARY.clear()
    STATE.update({"page": None, "step": "", "ses": "", "idx": 0, "total": None})


def want(n):
    return STEPS is None or n in STEPS


def process_hotel(context):
    for pg in context.pages[1:]:
        try:
            pg.close()
        except Exception:
            pass
    page = context.pages[0] if context.pages else context.new_page()
    page = enter_backend(context, page)
    page.bring_to_front()
    state = {"page": page}

    def _recover():
        """人工暂停并补充之后：重新选一个可用的后台页面，避免用到已经关掉/跳走的页面"""
        pg_, _ = find_backend_page(context)
        if pg_ is None:
            alive = [q for q in context.pages if not q.is_closed()]
            pg_ = alive[-1] if alive else context.new_page()
        state["page"] = pg_
        STATE["page"] = pg_
        try:
            pg_.bring_to_front()
        except Exception:
            pass
    RECOVER["fn"] = _recover

    def step(fn, *a):
        return lambda: fn(context, state["page"], *a)

    STATE["total"] = sum(1 for n_ in (1, 15, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14) if want(n_))
    STATE["idx"] = 0
    INTERRUPT["on"] = True
    print("\n💡 运行中随时在终端输入 p 再回车（也可输入 pause / 暂停 / cmd+s）= 暂停当前步骤，去浏览器里手动补充；"
          "补充完回车，脚本会重新检查并接着做，不会重复改已经对的内容。")

    if want(1): run("1 General info（先英文 + Estimated + 时间；再中文翻译）", step(general_info))
    if want(15): run("15 Generate url → Thats ok（紧接第 1 步之后；英文店名保存后再生成）", step(generate_url))
    if want(2): run("2 Internet policy", step(internet_policy))
    if want(3): run("3 Guest payment methods", step(payment_methods, list(BASE_PAYMENTS)))
    if want(4): run("4 Children policies", step(children_policy))
    if want(5): run("5 Important Information - Standard Phrases", step(standard_phrases))
    # 第 6 步（营业执照审核）已删除：不再打开 Hotel contracts、不上传/删除/Approve 任何执照；步骤编号不变
    if want(7): run("7 General info → 检查 VAT 6%（不切换 Status）", step(status_rto))
    if want(8): run("8 Internal → Finance → Invoicing details（公司名核对）", step(invoicing_details))
    if want(9): run("9 Rates & Availability → Rate plans（只保留 BNRNBF / BNRBF2）", step(rate_plans))
    if want(10): run("10 Property → Room details（只保留匹配值里的房型）", step(room_details_cleanup))
    if want(11): run("11 Property → Room details → 各房型 Edit（Custom name / 房间数 / 床型 / Children / Infants）", step(room_details_edit))
    if want(12): run("12 Internal → Room details（Local room name / Type of bedding 检查 → Save）", step(internal_room_details))
    if want(13): run("13 Room amenities（六项 All rooms，已选则不动）", step(room_amenities))
    if want(14): run("14 Rate plans → 点开 BNRNBF / BNRBF2 的小箭头（人工核对 Room types）", step(rate_plan_rooms_check))
    # 之后的步骤在这里继续加：联系人 …
    INTERRUPT["on"] = False
    print("\n================ 一眼看结果 ================")
    for k, v in SUMMARY.items():
        icon = "⚠" if re.search(r"手动|失败|未成功|停止|跳过|未 approve|未提交|中断", str(v)) else "✅"
        print(f" {icon} {k} — {v}")
    if MANUAL:
        print(f"\n ⚠ 一共有 {len(MANUAL)} 件事需要你人工处理，见下面「需要你关注的事项」。")
    print("\n================ 汇报 ================")
    if DRY_RUN:
        print("\n★★★ 本次是【试运行】（没有加 --write），下面的“→”只是计划，后台没有任何改动！"
              "\n    要真正写入请运行：python3 huazhu_booking_helper.py --write ★★★")
    print("\n===== 后台当前值 → 计划/已写入 =====")
    for item, cur, new in REPORT:
        print(f"{item}：当前「{cur}」 → 「{new}」")
    print("\n===== 执行结果 =====")
    for k, v in SUMMARY.items():
        print(f"{v} — {k}")
    if MANUAL:
        print("\n===== 需要你关注的事项 =====")
        for m_ in MANUAL:
            print(f"  · {m_[:300]}")
    else:
        print("\n运行中没有需要人工处理的事项。")
    if CONFIG.get("licence_premises"):
        print(f"\n★ 营业执照 Domicile/Business premises：{CONFIG['licence_premises']}")
    print(f"\n（发票抬头：{CONFIG['invoice_title']}）")
    try:        # 把结果也存成文本，方便事后查看 / 发给同事
        stamp = time.strftime("%Y%m%d_%H%M%S")
        rp = DEBUG_DIR / f"huazhu_report_{BK}_{stamp}.txt"
        lines = [f"华住上线助手 {VERSION} ｜ BK ID {BK} ｜ {CONFIG.get('hotel_name', '')} ｜ {'试运行' if DRY_RUN else '正式写入'}", ""]
        lines += ["== 执行结果 =="] + [f"{v} — {k}" for k, v in SUMMARY.items()]
        lines += ["", "== 后台当前值 → 计划/已写入 =="] + [f"{a_}：当前「{b_}」 → 「{c_}」" for a_, b_, c_ in REPORT]
        lines += ["", "== 需要人工处理 =="] + (MANUAL or ["（无）"])
        rp.write_text("\n".join(lines), encoding="utf-8")
        print(f"（本家结果已保存：{rp}）")
    except Exception:
        pass


def parse_args():
    ap = argparse.ArgumentParser(description=f"华住集团 Booking.com 上线助手 {VERSION}")
    ap.add_argument("input_file", nargs="?", help="可选：数据文件；不写则运行后粘贴")
    ap.add_argument("--write", action="store_true", help="正式写入（不加则只检查）")
    ap.add_argument("--licence-image", metavar="路径", help="营业执照图片（汉庭星空营业执照.png）；不写则自动在常用文件夹里找")
    ap.add_argument("--steps", metavar="步骤号", help="只跑指定步骤，例如 --steps 8 或 --steps 6,7,8；不写则全部")
    ap.add_argument("--from", dest="from_step", type=int, metavar="N", help="从第 N 步开始往后跑（例如中断后接着做：--from 8）；第 15 步（Generate url）不受影响")
    ap.add_argument("--rooms", metavar="房型", help="第 11、12 步只处理指定房型，例如 --rooms DR1 或 --rooms 1638256111（多个用逗号分隔）")
    ap.add_argument("--manual-confirm", action="store_true", help="恢复逐步确认（默认：除付款方式保存外自动继续）")
    ap.add_argument("--check-input", action="store_true", help="只解析输入，不打开浏览器")
    ap.add_argument("--translate-test", nargs=3, metavar=("店名", "地址", "城市"), help="离线测试地址清理和英文草稿")
    return ap.parse_args()


def read_text_file(path):
    try:
        return Path(path).read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return Path(path).read_text(encoding="gbk")


def _parses(text):
    """能解析、并且每家酒店都带了房型匹配值，才算粘贴完整（只有一行酒店信息时继续等）"""
    try:
        hotels = parse_hotels(text)
        return all(h["rooms"] for h in hotels)
    except Exception:
        return False


def read_pasted():
    """粘贴读取：逐字读取，最后一行没有回车也能读到（终端默认要按回车才把最后一行交给程序）。"""
    print("请粘贴酒店信息（每家：BK ID、店名、发票抬头）和匹配值房型表。两部分都读到后会自动开始；\n没有房型表的酒店，或没反应时，另起一行输入 END（或按 Ctrl+D）。")
    end_rx = re.compile(r"(?:^|\s)END\s*$", re.I)
    try:
        import select
        import termios
        import codecs
        fd = sys.stdin.fileno()
        old_attr = termios.tcgetattr(fd)
        if not sys.stdin.isatty():
            raise OSError("not a tty")
    except Exception:
        return _read_pasted_lines(end_rx)       # Windows / 非终端：退回按行读取，需要输入 END
    buf, hinted = "", False
    dec = codecs.getincrementaldecoder("utf-8")(errors="ignore")
    new_attr = termios.tcgetattr(fd)
    new_attr[3] = new_attr[3] & ~termios.ICANON         # 关闭按行缓冲；保留回显和 Ctrl+C
    new_attr[6][termios.VMIN] = 1
    new_attr[6][termios.VTIME] = 0
    termios.tcsetattr(fd, termios.TCSADRAIN, new_attr)
    try:
        while True:
            ready = select.select([fd], [], [], 1.0)[0]
            if ready:
                chunk = os.read(fd, 65536)
                if not chunk:
                    break
                txt = dec.decode(chunk).replace("\r\n", "\n").replace("\r", "\n")
                eof = "\x04" in txt
                txt = txt.replace("\x04", "")
                for ch in txt:
                    if ch in ("\x7f", "\b"):          # 手动输入时的退格
                        if buf and buf[-1] != "\n":
                            buf = buf[:-1]
                            sys.stdout.write("\b \b")
                            sys.stdout.flush()
                    else:
                        buf += ch
                if eof:
                    break
                if "\n" in txt and any(end_rx.search(l_) for l_ in buf.split("\n")[-3:]):
                    break
                continue
            # 1 秒没有新内容：看已读到的（含没有回车的最后一行）能不能解析
            if not buf.strip():
                continue
            if not buf.endswith("\n") and not end_rx.search(buf.split("\n")[-1]):
                buf += "\n"            # 这一段粘贴没带换行：补上，免得下一段粘贴和它连在一起
            last = buf.split("\n")[-1]
            if end_rx.search(last) or (buf.rstrip().split("\n")[-1] and end_rx.search(buf.rstrip().split("\n")[-1]) and not last):
                break
            if _parses(buf):
                print("\n（已读取完整信息：酒店信息 + 房型匹配值，自动结束粘贴）")
                break
            if not hinted:
                try:
                    parse_hotels(buf)
                    print("\n（目前只读到酒店信息，还没有房型匹配值；继续等待粘贴。没有房型表的话，另起一行输入 END）")
                except Exception:
                    print("\n（内容还不完整；如果已经粘贴完，请另起一行输入 END 再回车）")
                hinted = True
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_attr)
    lines = []
    for ln in buf.split("\n"):
        if end_rx.search(ln):
            ln = end_rx.sub("", ln)
            if ln.strip():
                lines.append(ln)
            break
        lines.append(ln)
    return "\n".join(lines)


def _read_pasted_lines(end_rx):
    lines = []
    while True:
        ln = sys.stdin.readline()
        if ln == "":
            break
        ln = ln.rstrip("\n")
        if end_rx.search(ln):
            ln = end_rx.sub("", ln)
            if ln.strip():
                lines.append(ln)
            break
        lines.append(ln)
    return "\n".join(lines)


def main():
    global DRY_RUN, LICENCE_IMAGE, STEPS, ROOMS_ONLY
    args = parse_args()
    if args.rooms:
        ROOMS_ONLY = {x.strip().upper() if not x.strip().isdigit() else x.strip() for x in re.split(r"[,，\s]+", args.rooms) if x.strip()}
    if args.steps:
        STEPS = {int(x) for x in re.findall(r"\d+", args.steps)}
    elif args.from_step:
        STEPS = set(range(args.from_step, 15))
    if sys.version_info < (3, 9):
        raise SystemExit(f"Python 版本太低（{sys.version.split()[0]}）：需要 3.9 或更高，请到 python.org/downloads 安装 3.13，安装时勾选 Add python.exe to PATH。")
    if args.translate_test:
        n, a, c = args.translate_test
        print("清理后的中文地址：", clean_address(a))
        d = english_drafts(n, a, c)
        print("英文店名：", d["name"], "\n英文地址：", d["address"], "\n英文城市：", d["city"])
        return
    try:
        print(f"脚本版本：{VERSION}（支持 3 种房型行写法；若这里显示的版本低于 v3.24，说明运行的是旧文件）")
        text = read_text_file(Path(args.input_file).expanduser()) if args.input_file else read_pasted()
        hotels = parse_hotels(text)
    except ValueError as e:
        raise SystemExit(f"数据格式有问题：{e}")
    for h in hotels:
        if not h["rooms"]:
            print(f"⚠ BK ID {h['bk_id']} 没有房型匹配值：删除价格计划 / 房型的步骤会被跳过")
        print(f"BK ID {h['bk_id']} ｜ {h['hotel_name']} ｜ 地址：{h.get('address') or '（未提供）'} ｜ 发票抬头：{h['invoice_title']}")
        for r_ in h["rooms"]:
            print(f"   房型 {r_['code']} ｜ {r_['cn']} ｜ {r_['en']} ｜ BK房型ID {r_['bk_room_id'] or '（运行时按名称对应）'} ｜ {r_['count']} 间 ｜ {r_['adults'] if r_['adults'] is not None else '—'} 人 ｜ {r_['bed']} ｜ {r_['area']}㎡ ｜ BNRNBF {r_['bnrnbf']} ｜ BNRBF2 {r_['bnrbf2']}")
    if args.check_input:
        return
    for h in hotels:
        h.setdefault("address", "")
        if not h["hotel_name"]:
            h["hotel_name"] = input(f"BK ID {h['bk_id']} 没有粘贴店名，请输入中文店名（用于显示和 General info 核对）：").strip() or h["bk_id"]
        if not h["invoice_title"]:
            h["invoice_title"] = input(f"BK ID {h['bk_id']} 没有粘贴发票抬头，请输入（G 列；留空则跳过 Invoicing details）：").strip()
    print(f"脚本版本：{VERSION}")
    DRY_RUN = not args.write
    global AUTO_RUN
    AUTO_RUN = not args.manual_confirm
    if AUTO_RUN and not DRY_RUN:
        print("自动模式：1-15 步连续运行；只有「付款方式保存」需要你输入 y，其余自动继续；某步有问题会停下来等你。")
    print(f"\n运行模式：{'只检查，不保存' if DRY_RUN else '正式写入（自动保存；英文店名/地址/城市会在终端里让你确认）'}")
    print(f"本次共 {len(hotels)} 家酒店")
    plan = [("1", "General info（英文 + 中文 + 邮编 + 时间）"), ("15", "Generate url"), ("2", "Internet"), ("3", "付款方式（含 CVC）"),
            ("4", "Children"), ("5", "Standard Phrases"), ("7", "VAT 检查"), ("8", "发票（含 Legal City）"), ("9", "Rate plans"),
            ("10", "删多余房型"), ("11", "房型 Edit"), ("12", "Internal 房型"), ("13", "Room amenities"), ("14", "Rate plan 核对")]
    print("将执行：" + " → ".join(f"{n_} {t_}" for n_, t_ in plan if want(int(n_))))
    print("你需要做的：① 登录/MFA ② 终端里核对英文草稿（回车采用）③ 付款方式「确认保存」输入 y ④ 终端里看到 ⚠ 的事项人工处理。"
          "  随时输入 p 回车可暂停补充。")
    try:
        import pypinyin  # noqa: F401
    except ImportError:
        print("⚠ 没装 pypinyin（英文草稿会是空的）：请先运行  python3 -m pip install pypinyin  （Windows 把 python3 换成 python）")
    if not ask("确认以上酒店并继续？", manual=not AUTO_RUN):
        raise SystemExit("用户取消")
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        raise SystemExit("未安装 playwright：请先运行下面两条（Windows 把 python3 换成 python）：\n"
                         "  python3 -m pip install playwright pypinyin\n  python3 -m playwright install chromium")
    results = []
    with sync_playwright() as p:
        context = launch_browser(p)
        try:
            for idx, h in enumerate(hotels, 1):
                reset_hotel_state()
                set_runtime_config(h)
                print(f"\n################ 第 {idx}/{len(hotels)} 家：{h['hotel_name']}（BK ID {BK}）################")
                status = "完成"
                try:
                    process_hotel(context)
                except KeyboardInterrupt:
                    raise
                except ResumeStep:
                    status = "中断（人工暂停后未继续）"
                except Exception as e:
                    status = f"中断（{type(e).__name__}）"
                    print(f"这一家执行中断：{(str(e).strip().splitlines() or [''])[0][:200]}")
                results.append((BK, h["hotel_name"], status, sum(1 for v in SUMMARY.values() if v == "手动处理")))
                if idx < len(hotels) and not (AUTO_RUN and status == "完成" and not MANUAL):
                    input("\n按 Enter 继续下一家（Ctrl+C 结束）...")
            if DEBUG_FILES:
                print("\n以下页面结构文件已导出到「下载」文件夹，需要时可发给维护者：")
                for f in DEBUG_FILES:
                    print("  " + Path(f).name)
            print("\n===== 本次汇总 =====")
            for bk, name, status, manual in results:
                print(f"{bk} ｜ {name} ｜ {status} ｜ 手动处理 {manual} 步")
            input("按 Enter 关闭浏览器...")
        finally:
            if context.pages:
                context.close()


if __name__ == "__main__":
    main()
