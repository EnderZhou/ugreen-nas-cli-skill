# 绿联 NAS CLI Skill

让支持本地命令的 AI 助手通过官方 `unc` 查询和管理 UGREEN NAS。这个社区项目提供中文操作指南和一个仅输出固定字段的诊断脚本。它与 WorkBuddy 绿联云连接器使用同一种 CLI，可复用当前操作系统用户已有的授权。

## 各平台入口

[SkillHub](https://skillhub.cn/skills/indiv-enderzhou/ugreen-nas-cli) · [ClawHub](https://clawhub.ai/enderzhou/ugreen-nas-cli) · [魔搭 ModelScope](https://www.modelscope.cn/skills/zptxwd/ugreen-nas-cli) · [技能派](https://skillpie.cn/skills?skill=ugreen-nas-cli)

## 先试这三句话

- “检查绿联 NAS 连接，分别说明哪些是已验证的，哪些还未知。隐藏账号和地址。”
- “在我指定的共享目录找最近的合同 PDF，最多列 20 条，不读文件内容。”
- “判断能否查看绿联相册里的分组。若只能看到文件，请明确说明。”

## 安装

1. 通过 WorkBuddy 绿联云连接器或绿联官方渠道安装 unc，在本机完成授权。确认目标客户端的终端可执行 `unc version`。无需向 AI 提供凭据。
2. 从 [Releases](https://github.com/EnderZhou/ugreen-nas-cli-skill/releases/latest) 下载技能 ZIP，对照 SHA256SUMS 校验，解压后将整个 ugreen-nas-cli 文件夹放到一个技能发现目录，例如 ~/.codex/skills/。也可从源码复制同名目录。入口为 ugreen-nas-cli/SKILL.md。
3. 如果已有同名技能，先备份至发现目录之外，避免重复加载。保留 WorkBuddy 自管的连接器及其文件。重新打开客户端会话并指定使用 ugreen-nas-cli。回退时移出社区目录，恢复备份。

## 检查连接

可选脚本需要 Python 3.10+，仅使用标准库。在源码或解压目录中运行以下命令。只使用受信任的 PATH 和官方 unc。

```sh
python ugreen-nas-cli/scripts/probe.py
python ugreen-nas-cli/scripts/probe.py --doctor
```

第一条检查版本、入口和授权。第二条额外运行在线诊断。脚本不保存原始输出。退出码 0 表示已取得所请求的检查结果，仍须查看各项警告。2 表示版本或入口读取失败，3 表示授权未确认，4 表示在线诊断异常或不完整。不会执行 NAS 写操作。

## 兼容性与验证

| 环境 | 已核对的行为 |
| --- | --- |
| WorkBuddy 绿联云连接器 1.0.2 | 配置要求 unc ≥ 0.1.56，使用 auth status 确认登录。最低版本没有单独实测 |
| Windows / unc 0.1.61 | 验证版本、授权及 doctor，识别九个业务入口 |
| Windows / unc 0.1.117 | 验证同一流程，另识别 photo、video。测试设备对两个委托帮助请求返回 404，媒体操作未验证 |

入口存在不保证设备支持。实际能力取决于 NAS 固件、应用、权限与 CLI 版本。详见[任务指南](ugreen-nas-cli/references/tasks.md)。未验证其他系统、客户端自动触发或变更操作。提交 [Issue](https://github.com/EnderZhou/ugreen-nas-cli-skill/issues) 时请只附脱敏结果。开发者可用 `python -B -m unittest discover -s tests` 运行离线测试。

## 许可

[MIT](LICENSE) 适用于本项目原创内容。项目由 EnderZhou 独立维护，与绿联及 WorkBuddy 无官方隶属关系。仓库不分发厂商 CLI、官方技能包、插件配置或认证数据。

## 依赖与权利说明

非官方绿联 NAS 助手。依赖 WorkBuddy 绿联云连接器初始化的 unc（https://cli.ugnas.com）及 NAS 授权。可选诊断使用 Python 3.10+。未附厂商 CLI、连接器、技能或凭据。 原创部分采用 MIT。详见 [随包声明](ugreen-nas-cli/NOTICE.txt)。发布前运行 `python verify_rights.py 发行包.zip`，逐一检查技能及专家包。
