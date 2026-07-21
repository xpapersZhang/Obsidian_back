# 倍福KL EL 步进驱动模块参数 总结资料

倍福KL EL 步进驱动模块参数
        其他参考tag：[倍福EL7041相关资料](倍福EL7041相关资料.md)    [EL7041-0052c测试项目资料 及总结](EL7041-0052c测试项目资料 及总结.md)   [倍福EL7047总结资料](倍福EL7047总结资料.md)

型号
步进电机驱动
电压
步进电机驱动
电流
Us
Up
编码器参数input
步进功能
(能够满足要求)
kl2531
8-24V
1.5/1.4=1.1
64ma/Kbus

5ma；
“0”:-3 V ... 5 V
“1”:15 V ... 30 V

最大步进频率125 kHz
kl2541
5-24v
5/1.4=3.5
35mA/Kbus
100ma
输入5-24V 5mA
5 mA:
“0”:-3 V ... 5 V
“1”:15 V ... 30 V
最大步进频率125,000 steps/s
EL7031
24V
1.5/1.4=1.1
140ma/Ebus
30ma+motor

5 mA:
"0":-3 V … 2 V
"1":2.5 V … 28 V
1000, 2000, 4000 or 8000 full steps/s (configurable)
EL7041
8-50V
5/1.4=3.5
140ma/Ebus
50ma
输入5-24V 5mA
400,000 increments/s (4-fold evaluation)
5 mA:
"0":-3 V … 2 V
"1":2.5 V … 28 V
1000, 2000, 4000, 8000, 16000, 32000 full steps/s (configurable)
EL7031-0030
24V
2.8/1.4=2
140ma/Ebus
（对应24V,30ma）
30ma+motor

1000, 2000, 4000 or 8000 full steps/s (configurable)
EL7041-0052
8-50V
5/1.4=3.5
140ma/Ebus
（对应24V,30ma）
50ma

configurable up to 8000 full steps/s

参考资料

[KL2541 | Stepper motor terminal 50 V DC, 5 A, with incremental encoder 参数](evernote:///view/30112/s6/1ce40f04-f450-469f-997b-a61806ed1416/1ce40f04-f450-469f-997b-a61806ed1416/)

[KL2531 | Stepper motor terminal 24 V DC, 1.5 A 参数](evernote:///view/30112/s6/067da617-3ec5-4b6a-a11c-77858fee40fa/067da617-3ec5-4b6a-a11c-77858fee40fa/)

[EJ7031 | Stepper motor module 24 V DC, 1.5 A 参数](evernote:///view/30112/s6/8926cbc3-db0c-4351-ad1a-3793f028063a/8926cbc3-db0c-4351-ad1a-3793f028063a/)

[EL7041 | Stepper motor terminal 50 V DC, 5 A, 参数](evernote:///view/30112/s6/3dfd235d-a788-41b9-89bc-c05ff23d90d7/3dfd235d-a788-41b9-89bc-c05ff23d90d7/)

[EL7031-0030 | Stepper motor terminal 24 V DC, 2.8 A 参数](evernote:///view/30112/s6/be11cf8b-1788-4a7e-ba86-a46899947349/be11cf8b-1788-4a7e-ba86-a46899947349/)

[EL7041-0052 | Stepper motor terminal 50 V DC, 5 A 参数](evernote:///view/30112/s6/4db8011c-d1a8-4045-8cf4-73bff8113cf2/4db8011c-d1a8-4045-8cf4-73bff8113cf2/)

其他相关附件
[ZB8610](http://www.beckhoff.com.cn/english/fieldbus_components_accessories/zb8610.md)
fan cartridge for EtherCAT and Bus Terminals

[EP7041-0002](http://www.beckhoff.com.cn/english/fieldbus_box/ep7041_0002.md)
stepper motor EtherCAT Box (industrial housing), IMAX = 5 A, 50 V, IP 67

[EL9576](http://www.beckhoff.com.cn/english/ethercat/el9576.md)
brake chopper terminal, 72 V, 155 µF