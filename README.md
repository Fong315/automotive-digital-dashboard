# STM32 汽车仪表盘实验课

**STM32F103 · CAN · LVGL 8.3 · Keil MDK**

从一帧 CAN 数据追到仪表上的转速指针。这里保留了课程各阶段的工程，方便对照发送端、接收端、界面和引导程序的实现。

A collection of STM32F103 teaching projects covering CAN, dashboard rendering, sensors and firmware updates. This public source edition omits some board drivers and artwork. See the [project inventory](PROJECTS.txt) before building. Intended for isolated teaching boards.

## 先读一帧数据

打开 [can_handle.h](36666666last/32Car_APP/BSP/Canif/can_handle.h) 看消息类型，再到 [can_handle.c](36666666last/32Car_APP/BSP/Canif/can_handle.c) 搜索 `E_UI_TYPE_RPM`。

以一条标识符为 `0x0B4`、前三个字节为 `AF 01 32` 的教学样例为例：

1. 接收端检查标识符和帧头 `AF`。
2. 类型 `01` 选中转速字段。第三个字节 `0x32` 被保存为十进制 50，这是收到的原始值。
3. 接收端置位刷新标志。沿着 `ui_get_rpm_value` 的调用查找显示逻辑，观察界面怎样取值并清除标志。

## 按目标选工程

| 想研究的内容 | 建议入口 |
| --- | --- |
| CAN 初始化和接收 | [02Can_Test_Ok](02Can_Test_Ok/Core/Src/main.c) |
| 温湿度采集 | [03Can_DHT11](03Can_DHT11) |
| 引导程序与应用分区 | [08Ymodem_Bootloader](08Ymodem_Bootloader) 和 [09Ymodem_APP](09Ymodem_APP) |
| 仪表数据源 | [29C8T6_Send_OK](36666666last/29C8T6_Send_OK) |
| 仪表界面与事件 | [32Car_APP](36666666last/32Car_APP) |
| 课程后期的五个配套工程 | [36666666last](36666666last) |

## 使用公开版

使用 Keil µVision 打开对应目录中 MDK-ARM 下的 .uvprojx。工程分别面向 STM32F103C8 和 STM32F103ZE，先核对设备、启动文件和板卡。部分中文注释需要 GBK 编码。

34 个工程中，9 个的显式文件引用已齐全。另 25 个需要本地依赖。建议从 02Can_Test_Ok 开始。运行以下命令列出缺项，工程名后的数字代表缺少的 FilePath 数量。

```sh
python3 tools/check_projects.py
```

已有同版课程源码时，可从本机 uint3code 目录补齐依赖。将下方路径换成实际目录，第一行只预览。第二行只复制清单中 SHA-256 匹配的文件，不覆盖已有文件。补齐的文件默认由 Git 忽略，请勿重新分发。

```sh
python3 tools/restore_local.py "/path/to/uint3code"
python3 tools/restore_local.py "/path/to/uint3code" --apply
python3 tools/check_projects.py
```

检查脚本只核对工程显式引用，不验证头文件搜索路径、工具链、链接或硬件行为。尚未在 Keil 中重编译或进行实板验证。请在独立实验板上学习，勿直接用于实车。

### 如何确认依赖已补齐

在仓库根目录运行 `python tools/check_projects.py --strict`。默认检查允许缺少已列入本地清单的依赖，遇到意外缺失的文件会报错。严格模式下，只要仍有检查项缺失就会返回非零退出码。它不能替代编译和实板验证。

## 发布范围与许可

原创课程代码和仓库工具使用 [MIT](LICENSE)。[第三方说明](THIRD_PARTY.md) 列出保留的许可与未随仓库分发的内容。反馈问题时请附工程路径、芯片型号、编译器版本和第一条错误信息。
