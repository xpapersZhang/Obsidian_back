# trinamic_TMCM6213 总结资料

Trinamic_TMCM6213 总结资料
进展

    进行单个负载测试（电压 速度 转矩下的测试）；参考 [基于智能驱动器的PD-1140的步进电机堵转检测.doc](evernote:///view/30112/s6/497a674a-614d-491d-b3c5-bde880cf83a6/497a674a-614d-491d-b3c5-bde880cf83a6/)及GF报告
测试

[1000step/s 和 200step/s 下的 Actual load value （2101H）](evernote:///view/30112/s6/0b4d9a9b-d0a5-4f67-bc3b-96b97566614c/0b4d9a9b-d0a5-4f67-bc3b-96b97566614c/)

[COE flag=P 表示过程变量，可以设置为PDO对象](evernote:///view/30112/s6/c9365015-d903-40fe-9c02-b3d5d680bf6f/c9365015-d903-40fe-9c02-b3d5d680bf6f/)

[6041h 状态字(DS402 state machine)](evernote:///view/30112/s6/42add312-2fe1-404f-b8e9-ebb7a2165bdf/42add312-2fe1-404f-b8e9-ebb7a2165bdf/)

[twincat NC设置](evernote:///view/30112/s6/7a2a904d-d3db-4532-8727-4c9ded750a9c/7a2a904d-d3db-4532-8727-4c9ded750a9c/)

[6060h 操作模式 =8](evernote:///view/30112/s6/5b3c0281-d5c9-4aa4-8320-16713583b004/5b3c0281-d5c9-4aa4-8320-16713583b004/)

[限位开关接线--标准适配5V NPN型传感器--需要转换为24V PNP型传感器](evernote:///view/30112/s6/20c866db-3d9e-432d-ba88-c1e9924989ac/20c866db-3d9e-432d-ba88-c1e9924989ac/)
手册

[TMCM-6213_CoE_firmware_manual_Fw1.07_Rev1.05.pdf](evernote:///view/30112/s6/76bc1cac-e820-4e3e-a896-461dfda3d1e5/76bc1cac-e820-4e3e-a896-461dfda3d1e5/)

['TMCM-6212_6213_hardware_manual_V091.pdf （6213-COE，](evernote:///view/30112/s6/6bef5668-cf14-4576-bd19-961f02db8036/6bef5668-cf14-4576-bd19-961f02db8036/)[6轴1.1A，215mm*100mm*21mm）](evernote:///view/30112/s6/6bef5668-cf14-4576-bd19-961f02db8036/6bef5668-cf14-4576-bd19-961f02db8036/)
应用

[MCC单元实现：使用trinamic ethercat6轴*2实现 德国TRINAMIC的EtherCAT6轴电机驱动控制器与TWINCAT配置](evernote:///view/30112/s6/556b6f38-46ab-469f-909f-2a1d91aba322/556b6f38-46ab-469f-909f-2a1d91aba322/)

[德国TRINAMIC的EtherCAT6轴电机驱动控制器与TWINCAT测试视频](evernote:///view/30112/s6/c35a9a98-33cb-47f1-adc2-1bf641fedfba/c35a9a98-33cb-47f1-adc2-1bf641fedfba/)
需要确定的几个问题

[tmcm6213 的xml文件？](evernote:///view/30112/s6/7830b66c-38f0-4415-9aaf-375020d2931f/7830b66c-38f0-4415-9aaf-375020d2931f/)

[6213模块的usb接口如何使用？](evernote:///view/30112/s6/45bed05f-d2d8-411d-9279-73fd5964edd8/45bed05f-d2d8-411d-9279-73fd5964edd8/)

[TMCL-IDEV3.0.7.0 只支持TMCM-6110？](evernote:///view/30112/s6/959533b9-339e-4cdf-bed0-5e99caec2504/959533b9-339e-4cdf-bed0-5e99caec2504/)

[emcy 数据格式-COE协议](evernote:///view/30112/s6/cbae778b-b99b-4be1-8eaa-cc18207d1928/cbae778b-b99b-4be1-8eaa-cc18207d1928/)