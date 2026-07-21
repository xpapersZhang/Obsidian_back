# comder 技术总结 -超级笔记

# comder 技术总结

## history 指令- Cmder

## Cmder 常用功能介绍

来源网址：[https://www.google.com.hk/search?hl=zh-CN&q=cmder%20%E4%BD%BF%E7%94%A8](https://www.google.com.hk/search?hl=zh-CN&q=cmder%20%E4%BD%BF%E7%94%A8)

Cmder 常用功能介绍

tab 自动路径补全；

ctrl + t 建立新页签；

ctrl + w 关闭页签;

ctrl + tab 切换页签;

ctrl + 1 快速切换到第1个页签

ctrl + n 快速切换到第n个页签( n值无上限)

alt + F4 关闭所有页签

ctr + r 历史命令搜索

##  cmder register all.bat

cmder以管理员身份运行终端，执行下面的命令即可。
cmder.exe /register all 增加右键

[](comder 技术总结 -超级笔记_files/cmder register all.bat)

## Cmder命令

[https://blog.csdn.net/heixueji/category_8508608.html](https://blog.csdn.net/heixueji/category_8508608.md)

cd ...返回上一级目录
cd ../..返回上两级目录
pwd显示工作路径
ls查看目录中的文件
ls -l显示文件和目录的详细资料
ls -a显示隐藏文件
tree显示文件和目录由根目录开始的树形结构
mkdir dir1创建一个叫做 ‘dir1’ 的目录
mkdir dir1 dir2同时创建两个目录
mkdir -p /tmp/dir1/dir2创建一个目录树
rm -f file1删除一个叫做 ‘file1’ 的文件
rmdir dir1删除一个叫做 ‘dir1’ 的目录
rm -rf dir1 dir2同时删除两个目录及它们的内容
mv dir1 new_dir重命名/移动 一个目录
cp file1 file2复制一个文件
cp dir/*. 复制一个目录下的所有文件到当前工作目录
cp -a /tmp/dir1 .复制一个目录到当前工作目录
cp -a dir1 dir2复制一个目录