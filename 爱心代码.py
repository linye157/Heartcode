import tkinter as tk
import random
import threading
import time
import math

# 生成爱心轨迹坐标
def generate_heart_points(num_points=50, scale=1.0):
    """生成爱心形状的坐标点"""
    points = []
    for i in range(num_points):
        t = (i / num_points) * 2 * math.pi
        # 爱心参数方程
        x = 16 * math.sin(t) ** 3
        y = -(13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t))
        points.append((x * scale, y * scale))
    return points

def show_warm_tip():
    """随机位置弹窗线程"""
    try:
        # 创建窗口
        window = tk.Tk()
 
        # 获取屏幕宽高
        screen_width = window.winfo_screenwidth()
        screen_height = window.winfo_screenheight()
        
        # 窗口大小
        window_width = 250
        window_height = 60
 
        # 随机窗口位置（确保窗口完全显示在屏幕内）
        x = random.randrange(0, screen_width - window_width)
        y = random.randrange(0, screen_height - window_height)
 
        # 设置窗口标题和大小位置
        window.title('想你')
        window.geometry(f"{window_width}x{window_height}+{x}+{y}")
 
        # 提示文字列表
        tips = [
            '多喝水哦~', '保持微笑呀', '每天都要元气满满',
            '记得吃水果', '保持好心情', '好好爱自己', '我想你了',
            '梦想成真', '期待下一次见面', '记得想我',
            '顺顺利利', '早点休息', '愿所有烦恼都消失',
            '别熬夜', '今天过得开心嘛', '天冷了，多穿衣服'
        ]
        tip = random.choice(tips)
 
        # 多样的背景颜色
        bg_colors = [
            'lightpink', 'skyblue', 'lightgreen', 'lavender',
            'lightyellow', 'plum', 'coral', 'bisque', 'aquamarine',
            'mistyrose', 'honeydew', 'lavenderblush', 'oldlace'
        ]
        bg = random.choice(bg_colors)
 
        # 创建标签并显示文字
        tk.Label(
            window,
            text=tip,
            bg=bg,
            font=('微软雅黑', 16),
            width=30,
            height=3
        ).pack()
 
        # 窗口置顶显示
        window.attributes('-topmost', True)
        
        # 10秒后销毁窗口
        window.after(10000, window.destroy)
        
        window.mainloop()
    except Exception as e:
        print(f"Error creating window: {e}")

def show_heart_window(x, y, index):
    """在指定位置显示爱心窗口（使用与随机窗口相同的样式）"""
    try:
        window = tk.Tk()
        
        # 窗口大小（与随机窗口相同）
        window_width = 250
        window_height = 60
        
        # 设置窗口位置
        window.title('想你')
        window.geometry(f"{window_width}x{window_height}+{int(x)}+{int(y)}")
        
        # 提示文字列表（与随机窗口相同）
        tips = [
            '多喝水哦~', '保持微笑呀', '每天都要元气满满',
            '记得吃水果', '保持好心情', '好好爱自己', '我想你了',
            '梦想成真', '期待下一次见面', '记得想我',
            '顺顺利利', '早点休息', '愿所有烦恼都消失',
            '别熬夜', '今天过得开心嘛', '天冷了，多穿衣服'
        ]
        tip = random.choice(tips)
        
        # 多样的背景颜色（与随机窗口相同）
        bg_colors = [
            'lightpink', 'skyblue', 'lightgreen', 'lavender',
            'lightyellow', 'plum', 'coral', 'bisque', 'aquamarine',
            'mistyrose', 'honeydew', 'lavenderblush', 'oldlace'
        ]
        bg = random.choice(bg_colors)
        
        # 创建标签并显示文字（与随机窗口相同）
        tk.Label(
            window,
            text=tip,
            bg=bg,
            font=('微软雅黑', 16),
            width=30,
            height=3
        ).pack()
        
        # 窗口置顶显示
        window.attributes('-topmost', True)
        
        # 15秒后销毁窗口
        window.after(15000, window.destroy)
        
        window.mainloop()
    except Exception as e:
        print(f"Error creating heart window: {e}")

def draw_heart_with_windows():
    """用窗口绘制爱心"""
    # 获取屏幕尺寸
    root = tk.Tk()
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    root.destroy()
    
    # 屏幕中心点
    center_x = screen_width // 2
    center_y = screen_height // 2
    
    # 爱心缩放比例（屏幕的1/4，窗口大小为250x60）
    scale = min(screen_width, screen_height) / 4 / 16
    
    # 生成爱心坐标点
    heart_points = generate_heart_points(num_points=50, scale=scale)
    
    # 为每个点创建窗口
    threads = []
    for i, (hx, hy) in enumerate(heart_points):
        # 计算窗口位置（转换到屏幕坐标，窗口大小为250x60）
        window_x = center_x + hx - 125  # 250/2 = 125
        window_y = center_y + hy - 30   # 60/2 = 30, 注意这里改为+hy使爱心正向
        
        # 创建线程
        t = threading.Thread(target=show_heart_window, args=(window_x, window_y, i+1))
        threads.append(t)
        t.start()
        
        # 延迟启动，形成动画效果
        time.sleep(0.1)
    
    return threads

# 主程序
if __name__ == "__main__":
    print("开始创建窗口...")
    print("线程1: 随机位置弹窗")
    print("线程2: 爱心图案绘制")
    
    all_threads = []
    
    # 线程1: 随机弹窗（30个窗口）
    random_threads = []
    for i in range(30):
        t = threading.Thread(target=show_warm_tip)
        random_threads.append(t)
        all_threads.append(t)
        time.sleep(0.1)
        t.start()
    
    # 稍微延迟后启动爱心绘制
    time.sleep(1)
    
    # 线程2: 爱心图案绘制
    print("\n开始绘制爱心...")
    heart_threads = draw_heart_with_windows()
    all_threads.extend(heart_threads)
    
    print(f"\n总共创建了 {len(all_threads)} 个窗口线程")
    print("所有窗口将在10-15秒后自动关闭")