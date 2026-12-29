# 分析角色：本地部署与恢复

分析契约版本 `2026.12.28.1`，代码以源码仓库 `york6668/market-roles` 的指定提交为准。新版 Codex 云端环境用于开发和离线验证。本地机器拥有数据、游标、证据、策略、研究上下文、投递状态、资产事实和登录。机器身份及现行绑定从目标节点原入口发现；采集机绑定由采集角色另行维护。

## 当前运行位置与历史布局

实际运行以目标节点的 `node.json`、固定发布目录、Compose 配置、镜像和挂载为准。源码说明不保存机器的当前版本表；主机别名、同名路径和历史成功状态不能替代目标节点身份及本次操作核验。本地执行入口和文件存放位置不保证模型在设备内处理全部材料；进入模型的正文与工具输出按任务已有授权和资料范围分别选择，不从部署位置推导零云传输。

Docker 节点通过宿主版本入口固定核心版本。先核固定发布、活动执行、未结投递与状态版本。在空闲窗口统一切换方法、角色、读取器、服务和维护程序。停用的旧脚本和历史目录不能接管当前判断。恢复在当前数据契约下完成。

## 参考源码与本机配置

`analysis-contract.json` 不包含机器路径。`machine-analysis.example.json` 仅含占位字段。node_config 指向节点原配置，skill_dir 与该节点的 current 发布一致。仅为单独配置的 reader 渲染候选时读取原有 reader_minute。

参考 JSON 格式为 `market-role-source-v1`，`role=analysis`。源码按显式文件表选择；排除 `.strategy`、数据库、日志、真实市场附件、个人事实文件、凭据、Codex 登录、自动任务 memory/history、旧真实报告 fixture 和 rollback 资料。验证所需合成状态及其构造程序由当前任务在临时位置准备，不随正式源码保存、导出或成为安装依赖。

先核对所选角色完整提交及其来源组合：文件映射以该源码提交的 `roles/source-map.json` 为准，核心与共享证据沿该提交已有 gitlink 及核心 `export-manifest.json` 确认。优先复用来源相同且已有适用验证的候选；缺少时才从指定 Git 提交正常导出到新目录。导出不安装服务、不开始分析或发送，也不自动决定独立部署的节点核心版本：

```sh
python3 roles/export_role.py analysis /absolute/new/reference
```

参考布局为 `telegram_reader/`、`skill/btc-core-strategy/`、`project-methods/`、`roles/`。可将当前 Skill 放入本机用户 skills 目录，或先通过本机配置指向参考目录做验证。方法引用相对实际 Skill 位置生成。内容 revision 1–9 原样兼容读取，新运行按所安装核心版本的方法准备；revision 9 具备完整组合取舍、事前记录及源绑定反馈接口；正式状态只有经过实际评估与采纳才进入新内容版本。保留原 `write-policy.json` 和运行上下文，不从旧叙述、rollback 或历史配置建议补造风险评估。沿现有小时任务跟踪个人风险和报告消费的实际覆盖，不因安装或离线测试通过关闭自然验收。

只读检查与真实策略入口：

```sh
/usr/bin/python3 roles/analysis_role.py --config /absolute/machine.json check
/usr/bin/python3 roles/analysis_role.py --config /absolute/machine.json strategy -- status
```

`check` 核代码布局和配置文件。`strategy -- status` 只核活动身份。真实交易任务用核心 enter 回执提供的固定脚本和解释器，仅已进入的原生身份可以调用 `strategy -- trading --run-id <身份>`。同一身份接续原任务。分析判断、账户、发送和实收都需对应业务证据。

核对该节点采集端的实际提交、签名来源、ETF 持仓与资金流、附件结构和质量字段。上层导出不含已部署采集端的特定模块时，发布清单应引用该提交的已验证解析文件和校验值，保留在用能力。按最新正文及对应附件独立核 BTC、QQQ、VOO。过期、缺件、标的错配均暴露对应缺口，不回取旧报告。

## reader 与 Codex 任务分别恢复

reader 需要本机 Python 3.9+ 和 `keyring==25.7.0`。原机器 venv 直接复用；新机器在目标 reader 位置建立 venv 后按 `telegram_reader/requirements.txt` 安装。登录和 token 单独在本机准备，不从云端或源码 JSON 取回。不要再次 configure 清空或替换已恢复的频道绑定和游标。

新安装可以用以下命令生成候选 plist（仅生成，未安装）：

```sh
/usr/bin/python3 roles/analysis_role.py --config /absolute/machine.json render-reader /absolute/candidate.plist
```

候选使用本机配置明确提供的 `reader_minute`，不增加 `RunAtLoad`/`KeepAlive`。helper 运行 reader；候选中只有路径变量，不嵌入 token。通过 `launchctl bootstrap gui/<uid> <plist>` 安装 reader，原服务回滚使用保存的原 plist 和原代码。修改既有机器时只替换确有变化的运行模块，保留原 plist、venv、数据、Keychain 和项目链接；等待下一次自然运行，不额外真实推送。

Codex 分析沿当前有效职责和原计划任务入口承接，报告目的地按仍有效的用户要求核实。源码文件、普通 launchd 或 Python 不构成模型分析自动任务。任务查询、暂停、恢复和路径调整通过 Codex 的原生任务工具或界面；禁止手写/改写 `automation.toml`。恢复时按当前有效要求核对仍适用的调度、项目、目的地及通知设置，不创建第二个 BTC 主任务，也不修改独立重大事件任务。新机器须先完成本机 Codex 登录、项目与目的地选择；静态参考包不能恢复这些登录和会话权限。[OpenAI 官方调度说明](https://learn.chatgpt.com/docs/automations?surface=app)也要求涉及本地文件时保持机器和应用运行。

## 当前状态恢复

通过 `analysis_role.py --config <本机配置> recovery-inputs` 核当前 Docker 写入者、schema 与未完成操作。读取核心服务 `storage.status` 核本次维护结果和恢复集。配置、钥匙串和用户事实分开沿原渠道管理。分析数据库使用核心 `BTC_LIVE_RECOVERY_V2`，不得把历史目录、过期缓存或已清除的原件恢复为有效事实。

在既有核心服务的空闲窗口按服务 README 的 backup 与 restore-database 操作。恢复到独立空库，核对内容摘要、版本关系、当前账本、未结义务、投递身份、reader 游标和三标的实际读取结果。重新按当前时刻筛选，核对当前实收底稿、有效判断以及仍可验证的条件。不可用旧快照覆盖新成交、投递或用户决定。故障限于对应功能，保留未核实效果并沿原身份查证。

## 附件修复边界与验收

已定位的一类 `attachment_unavailable` 来自历史附件积压占满单轮 20 件下载预算。判断此问题时按本地正文、附件、消费游标和下载状态核对，不把来源质量缺口误判为传输问题；现有冻结材料不回填、旧缺口不抹除。真实消息身份和自然运行证据保留在节点本地。

以每个标的最新正文的当前直接回复选择下载。旧正文或被替代的文件不进入本轮下载预算。到期文件才可发起读取，同一文件只允许一次明确临时故障恢复，元数据读取与文件下载共用一次。失败仍记录原件身份、失败分类和下次可试时间。原有来源质量核验保持不变。reader gap 导出含正文/附件身份和下载状态，策略冻结保留必要 report/bundle/transport 身份，排除 file_id、chat_id、采集 prose；身份不能提升事实可信度。VOO 的代理关系、UNKNOWN 复权与质量缺口不修成可分析。

源码参考包可由 `roles/verify_analysis_reference.py` 解包，核给定格式、路径和 Python 语法；它不执行包内测试或确认完整业务行为。行为验收由当前任务从有效契约和实际 reader/核心组合选择临时输入与验证，按本次范围隔离网络、凭据、发送和生产调度。涉及恢复时核真实状态、游标、研究与投递身份；实际模型判断、发送、环境发布及自然调度分别需要实际证据，旧案例不形成永久入口。

## 独立核心发布

核心版本由 `core/btc-core-strategy` 的 Git 提交确定。使用核心的 `scripts/release.py` 与本机节点配置安装，正式模板见核心 `tasks/hourly.md`，恢复方式见 Skill 的 `references/releases.md`。Skill、正式代码与方法同版发布，不单独复制 Skill 文件夹；测试材料按项目临时生命周期管理，不纳入源码包或安装条件。旧 `build_analysis_reference.py` 仍可生成角色源码包，但改从本仓库及固定 submodule 导出，不读取资产项目中的核心副本。

## 投资决策候选与采用

完整方法由核心 references/investment-process.md 持有。两套输入在原组合决定处汇合，reader保持公开数据职责；不把个人账本送入公开市场阶段，不将模拟或建议投射为实际成交。源绑定账本和评价属于个人状态，沿既有备份/恢复目录维护，不随源码导出。用户要求手机报告验收后采用时，先在工作区验证代码及完整报告候选；Git/submodule发布、安装和current切换是后续明确步骤。未验收的候选不得提前切换生产，也不为验收新增市场通知或任务。
