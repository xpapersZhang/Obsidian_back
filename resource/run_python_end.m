%%  显示python 的版本
pe = pyenv;
pe.Version

%% 设置Python环境
pe = pyenv;
if ~strcmp(pe.Status, 'Loaded')
    pyenv('Version', '3.8');  % 使用您系统中安装的Python版本
end

%% 将Python脚本所在目录添加到Python路径
if count(py.sys.path, pwd) == 0
    insert(py.sys.path, int32(0), pwd);
end

%% 导入Python模块
mod = py.importlib.import_module('my_module_end');
py.importlib.reload(mod);  % 重新加载模块以确保获取最新更改

%% 测试
try
    % 调用max函数
    a = int32(4);
    b = int32(5);
    result_max = mod.max(a, b);
    fprintf('max(%d, %d) = %d\n', a, b, double(result_max));
    
    % 调用max1函数
    result_max1 = mod.max1(a, b);
    fprintf('max1(%d, %d) = %d\n', a, b, double(result_max1));
    
    % 调用maxtrix1函数
    result_matrix1 = mod.maxtrix1();
    disp('maxtrix1()的结果：');
    disp(double(result_matrix1));
    
    % 调用maxtrix2函数
    result_matrix2 = mod.maxtrix2();
    fprintf('maxtrix2()的结果：%d\n', double(result_matrix2));
    
    % 调用maxtrix3函数
    result_matrix3 = mod.maxtrix3();
    fprintf('maxtrix3()的结果：%d\n', double(result_matrix3));
    
catch ME
    fprintf('发生错误：%s\n', ME.message);
end