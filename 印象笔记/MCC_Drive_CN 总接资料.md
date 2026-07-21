# MCC_Drive_CN 总接资料

MCC_Drive_CN 总接资料

原理图

[ECAT_DRV.pdf (工鼎科技做的EtherCAT步进驱动器)](evernote:///view/30112/s6/a556f790-623b-4758-a746-e587563c706c/a556f790-623b-4758-a746-e587563c706c/)

[STM32 控制核心 和 转换枢纽](evernote:///view/30112/s6/a72173f0-e442-4ced-b913-a7121734f258/a72173f0-e442-4ced-b913-a7121734f258/)

[驱动控制核心芯片？？](evernote:///view/30112/s6/ed66e24c-5df8-4844-8601-2f768c8cd910/ed66e24c-5df8-4844-8601-2f768c8cd910/) （pin>89）

[控制器 到 驱动器 SPI通讯 是有光电隔离](evernote:///view/30112/s6/6dd3c659-56be-4b0d-814c-1460ca1c1b45/6dd3c659-56be-4b0d-814c-1460ca1c1b45/)（控制器与ET1100 SPI通讯无隔离）

[限位开关信号（接入--隔离--stm32）](evernote:///view/30112/s6/43b63323-4ba0-46d1-87ac-085835712ab5/43b63323-4ba0-46d1-87ac-085835712ab5/)

几个接地

[GND (stm32 et1100芯片的GND)](evernote:///view/30112/s6/d8416751-c728-4d1c-a9e4-6e5e808f486a/d8416751-c728-4d1c-a9e4-6e5e808f486a/)

[SGND](evernote:///view/30112/s6/02808028-bf3f-4201-9f8f-1552ecb1749b/02808028-bf3f-4201-9f8f-1552ecb1749b/)--驱动板板子的接地-驱动器内没有用

[PGND（对应外部 P24V ）](evernote:///view/30112/s6/02876977-9099-4f9b-81b1-9f4d3555aae7/02876977-9099-4f9b-81b1-9f4d3555aae7/)

[MGND（MV5 MV33 都是从M48V转换过来的）](evernote:///view/30112/s6/03d93a81-5b7f-4c98-917d-445f12328995/03d93a81-5b7f-4c98-917d-445f12328995/)

[V33电压的产生于 P5V的 Pin针脚P5V](evernote:///view/30112/s6/ab38ee41-1343-442c-8f12-ae2be457a823/ab38ee41-1343-442c-8f12-ae2be457a823/)(stm32也是使用V33，stm32的V33 最好从P24V转换过来)？？？

产品测试

[今天上午看了工鼎科技的，驱动器产品。们的外壳 3d 打印还是不错的，非常精细](evernote:///view/30112/s6/20ec5fd0-c4e5-48da-881a-3101f3f8436d/20ec5fd0-c4e5-48da-881a-3101f3f8436d/)

芯片资料

[LM2901](evernote:///view/30112/s6/685adad7-3db5-4a5c-8cc7-e337d551bd49/685adad7-3db5-4a5c-8cc7-e337d551bd49/) 功能框图 参数

[LM2901 LOW POWER QUAD VOLTAGE COMPARATORS](evernote:///view/30112/s6/2aca273e-8fcc-4ff3-80ef-00e642a25234/2aca273e-8fcc-4ff3-80ef-00e642a25234/)

[24LC16BT-I/OT](evernote:///view/30112/s6/93668545-a091-460e-bed9-6876ca98c988/93668545-a091-460e-bed9-6876ca98c988/) 16K I2C™ Serial [EEPROM](evernote:///view/30112/s6/93668545-a091-460e-bed9-6876ca98c988/93668545-a091-460e-bed9-6876ca98c988/)

[MP4570 3A, 4.5V-55V Input, 同步降压变换器（3.3V输出）](evernote:///view/30112/s6/7b47be76-b470-4378-b69d-4b883128150f/7b47be76-b470-4378-b69d-4b883128150f/)

[MP4570.pdf](evernote:///view/30112/s6/e5e10b6c-d678-4f2a-8162-cb1b6a804acd/e5e10b6c-d678-4f2a-8162-cb1b6a804acd/)

[MP4570 框图](evernote:///view/30112/s6/d650c3e9-46e5-4842-9ae9-ce27b931d163/d650c3e9-46e5-4842-9ae9-ce27b931d163/)

[MP4570 DC DC 开关稳压器](evernote:///view/30112/s6/edfbcd40-0b36-4d8a-b365-7992486567c1/edfbcd40-0b36-4d8a-b365-7992486567c1/)

[LBAV99LT1G](evernote:///view/30112/s6/af70b398-480b-41e7-a389-fd5ca91f53cd/af70b398-480b-41e7-a389-fd5ca91f53cd/) Dual Series Switching Diode

[STM32F103C8T6.pdf](evernote:///view/30112/s6/b889fbc7-3e5f-4856-bf56-f61d46b8e39a/b889fbc7-3e5f-4856-bf56-f61d46b8e39a/)

[STM32F103C8T6](evernote:///view/30112/s6/1e0a720c-6ea1-46d4-ab6f-9dd052d16c4a/1e0a720c-6ea1-46d4-ab6f-9dd052d16c4a/) Performance line, ARM-based 32-bit MCU with Flash, USB, CAN, seve