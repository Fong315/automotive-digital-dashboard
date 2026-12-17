# Third-party notices · 第三方说明

The root MIT license applies only to original course code and repository tools. Existing copyright notices and component licenses remain in effect.

- STMicroelectronics HAL and device support files retain their original terms. See the [HAL notice](32Car_APP/Drivers/STM32F1xx_HAL_Driver/LICENSE.txt), [device notice](32Car_APP/Drivers/CMSIS/Device/ST/STM32F1xx/LICENSE.txt) and individual source headers, including ST's YMODEM code.
- CMSIS retains its [Apache 2.0 license](32Car_APP/Drivers/CMSIS/LICENSE.txt).
- LVGL and its demos retain the [LVGL license](32Car_APP/midware/LICENCE.txt). Bundled components such as LodePNG, TJpgDec and QR Code generator retain notices in their own files. Generated UI sources retain their SquareLine Studio headers.

公开版保留课程的目录名及工程相对路径，排除了单独的厂商例程、液晶和触控驱动、OLED 驱动、部分图像和字体、ISO-TP 核心及 GIF 解码依赖。工程引用详见 [PROJECTS.txt](PROJECTS.txt)。本地补齐文件不受本仓库 MIT 授权。

未收录独立素材包、课件、工具程序、固件、编译缓存或内部 Git 历史。已去掉调用原电脑绝对路径下 Keil5_disp_size_bar.exe 的步骤，保留工程中原有的 fromelf 命令。
