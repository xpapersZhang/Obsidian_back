import piexif
from fractions import Fraction

# 定义一个函数，将浮点数转换为适合 EXIF 格式的分数
def to_deg(value, loc):
    if value < 0:
        loc_value = loc[0]
    elif value > 0:
        loc_value = loc[1]
    else:
        loc_value = ''
    abs_value = abs(value)
    deg = int(abs_value)
    t1 = (abs_value - deg) * 60
    min = int(t1)
    sec = round((t1 - min) * 60, 5)
    return (deg, 1), (min, 1), (int(sec * 100000), 100000), loc_value

# 照片文件路径
photo_path = 'G:\\手机照片\\K20Pro照片\\DCIM\\Camera\\IMG_20191012_163655.jpg'

# 经纬度信息
latitude = 31.369303
longitude = 104.820481

# 将经纬度转换为适合 EXIF 格式的分数
lat_deg = to_deg(latitude, ['S', 'N'])
lon_deg = to_deg(longitude, ['W', 'E'])

# 创建 EXIF 数据字典
exif_dict = {
    'GPS': {
        piexif.GPSIFD.GPSLatitudeRef: lat_deg[3],
        piexif.GPSIFD.GPSLatitude: lat_deg[:3],
        piexif.GPSIFD.GPSLongitudeRef: lon_deg[3],
        piexif.GPSIFD.GPSLongitude: lon_deg[:3]
    }
}

# 获取原始的 EXIF 数据
original_exif = piexif.load(photo_path)

# 将 GPS 数据合并到原始 EXIF 数据中
original_exif.update(exif_dict)

# 将更新后的 EXIF 数据写入照片
piexif.insert(piexif.dump(original_exif), photo_path)