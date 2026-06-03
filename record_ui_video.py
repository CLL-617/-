# -*- coding: utf-8 -*-
"""基于真实系统界面录制介绍视频（含讲解字幕 + 语音旁白）。"""

import subprocess, time, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from moviepy import ImageSequenceClip, AudioFileClip, VideoFileClip, concatenate_audioclips
from playwright.sync_api import sync_playwright
import edge_tts, asyncio

W, H = 1920, 1080
FPS = 2
OUTPUT = r"E:\claude code\系统介绍视频.mp4"
SS_DIR = r"E:\claude code\screenshots"
AUDIO_DIR = r"E:\claude code\audio_parts"
PORT = 8511
BASE = f"http://localhost:{PORT}"

# 侧边栏导航顺序（与 app.py 中 st.sidebar.radio 一致）
NAV_OPTIONS = ["实况看板", "发布物品", "浏览物品", "我的物品", "求购意向",
               "智能匹配", "消息中心", "评分记录", "个人资料"]


def get_font(size, bold=False):
    path = "C:/Windows/Fonts/msyhbd.ttc" if bold else "C:/Windows/Fonts/msyh.ttc"
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def draw_subtitle_bar(draw, lines, y_start=H - 180):
    bar_h = 30 + len(lines) * 36
    draw.rectangle([0, y_start, W, y_start + bar_h], fill=(0, 0, 0))
    for i, line in enumerate(lines):
        draw.text((60, y_start + 12 + i * 36), line, font=get_font(24), fill=(255, 255, 255))


def add_overlay(img_path, title, subtitle="", narration_lines=None):
    img = Image.open(img_path).convert("RGB").resize((W, H), Image.LANCZOS)
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, W, 88], fill=(15, 23, 42))
    draw.text((50, 15), title, font=get_font(34, True), fill=(255, 255, 255))
    if subtitle:
        draw.text((50, 55), subtitle, font=get_font(20), fill=(180, 190, 210))
    draw.rectangle([0, H - 4, W, H], fill=(37, 99, 235))
    if narration_lines:
        draw_subtitle_bar(draw, narration_lines)
    img.save(img_path)
    return img


def make_slide(title, sub, narration_lines, secs):
    img = Image.new("RGB", (W, H), (15, 23, 42))
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, W, 5], fill=(37, 99, 235))
    draw.rectangle([0, H - 5, W, H], fill=(37, 99, 235))
    draw.rectangle([70, H // 2 - 120, 78, H // 2 + 60], fill=(37, 99, 235))
    font_t = get_font(46, True)
    bbox = draw.textbbox((0, 0), title, font=font_t)
    draw.text(((W - bbox[2] + bbox[0]) // 2, H // 2 - 80), title, font=font_t, fill=(255, 255, 255))
    if sub:
        font_s = get_font(26)
        bbox2 = draw.textbbox((0, 0), sub, font=font_s)
        draw.text(((W - bbox2[2] + bbox2[0]) // 2, H // 2 + 10), sub, font=font_s, fill=(148, 163, 184))
    if narration_lines:
        draw_subtitle_bar(draw, narration_lines)
    return [np.array(img)] * (secs * FPS)


def wait_st(t=60):
    import urllib.request
    s = time.time()
    while time.time() - s < t:
        try:
            urllib.request.urlopen(BASE, timeout=2)
            return True
        except:
            time.sleep(1)
    return False


def gen_tts(text, out_path):
    """用 edge-tts 生成中文语音。"""
    voice = "zh-CN-XiaoxiaoNeural"
    communicate = edge_tts.Communicate(text, voice)
    asyncio.run(communicate.save(out_path))
    return out_path


def get_audio_duration(path):
    """获取音频时长（秒）。"""
    try:
        clip = AudioFileClip(path)
        dur = clip.duration
        clip.close()
        return dur
    except:
        return 5


def navigate_to(page, nav_text, timeout=15):
    """通过点击侧边栏 radio 导航到指定页面。"""
    idx = NAV_OPTIONS.index(nav_text) if nav_text in NAV_OPTIONS else -1
    if idx < 0:
        return False

    radios = page.locator('[data-testid="stSidebar"] input[type="radio"]')
    try:
        radios.nth(idx).click(force=True)
    except Exception:
        # 备用：点击 label
        labels = page.locator('[data-testid="stSidebar"] label')
        for i in range(labels.count()):
            if nav_text in labels.nth(i).inner_text():
                labels.nth(i).click()
                break

    # 等待页面加载完成
    try:
        page.wait_for_load_state("networkidle", timeout=timeout * 1000)
    except Exception:
        pass
    time.sleep(3)
    return True


def run():
    os.makedirs(SS_DIR, exist_ok=True)
    os.makedirs(AUDIO_DIR, exist_ok=True)

    # ===== 定义各段内容（精简版，目标 ~4 分钟）=====
    sections = [
        {
            "title": "校园二手图书智能定价与交易匹配系统",
            "subtitle": "基于 Streamlit 的智能应用 — 系统功能演示",
            "lines": [
                "面向中科院校园场景的二手物品交易平台，集成智能定价、精准匹配、安全交易三大核心能力。",
                "采用 Streamlit 全栈架构，Python 统一前后端，零 HTML/CSS/JS 代码。",
            ],
            "tts": "大家好，下面为大家介绍我们的作品：校园二手图书智能定价与交易匹配系统。"
                   "本系统面向中科院校园场景，集成智能定价、精准匹配和安全交易三大核心能力，"
                   "采用 Streamlit 全栈架构，用 Python 统一前后端开发。",
            "nav": None,
        },
        {
            "title": "系统架构",
            "subtitle": "展示层 → 业务层 → 算法层 → 数据层",
            "lines": [
                "展示层：Streamlit + Plotly 可视化。业务层：9 个功能页面覆盖全流程。",
                "算法层：RandomForest 定价 + 四维匹配。数据层：SQLite 8 张表。",
            ],
            "tts": "系统分为四层架构。展示层使用 Streamlit 和 Plotly 可视化图表。"
                   "业务层包含九个功能页面，覆盖发布、搜索、匹配、消息、评分全流程。"
                   "算法层是随机森林定价模型和四维加权匹配算法。数据层使用 SQLite 数据库，共八张表。",
            "nav": None,
        },
        {
            "title": "用户登录",
            "subtitle": "学号登录 / 新用户注册",
            "lines": [
                "学号登录，密码使用 PBKDF2-HMAC-SHA256 加盐哈希存储，12 万次迭代。",
            ],
            "tts": "首先是用户登录页面。系统采用学号加密码的登录方式，"
                   "密码使用 PBKDF2 算法加盐哈希存储，十二万次迭代，确保密码安全。",
            "nav": "login",
        },
        {
            "title": "实况看板",
            "subtitle": "实时统计在售物品、用户数、成交趋势、类别占比、价格分布",
            "lines": [
                "顶部五个核心指标，下方四个 Plotly 可视化图表，底部实时活动流。",
            ],
            "tts": "登录后进入实况看板。顶部展示在售物品数、用户数等五个核心指标，"
                   "下方是发布趋势折线图、类别饼图、价格分布图和热门搜索词四个图表，"
                   "底部实时展示最近发布和成交的动态信息。",
            "nav": "实况看板",
        },
        {
            "title": "发布物品",
            "subtitle": "填写物品信息后 RandomForest 模型自动生成建议价格",
            "lines": [
                "卖家填写信息后，系统调用 RandomForest 模型自动计算建议价格。",
                "模型 MAE=1.98 元，R²=0.855，基于 821 条成交数据训练。",
            ],
            "tts": "发布物品页面。卖家填写名称、类别、原价、新旧程度等信息后发布。"
                   "系统自动调用随机森林定价模型计算建议价格，"
                   "模型基于八百多条成交数据训练，平均误差不到两元。",
            "nav": "发布物品",
        },
        {
            "title": "浏览物品",
            "subtitle": "多维度筛选（关键词/类别/校区/价格）+ 6 种排序",
            "lines": [
                "支持关键词搜索、类别、校区、价格区间多维筛选，6 种排序方式。",
            ],
            "tts": "浏览物品页面支持多维度搜索筛选，可按关键词、类别、校区和价格区间过滤，"
                   "支持六种排序方式。物品卡片展示卖家信息、书籍元数据和新旧评分。",
            "nav": "浏览物品",
        },
        {
            "title": "我的物品",
            "subtitle": "管理已发布物品，编辑价格与描述，登记成交记录",
            "lines": [
                "卖家管理已发布物品，编辑价格、描述，登记成交记录。",
            ],
            "tts": "我的物品页面用于卖家管理已发布的物品，可以编辑价格和描述，"
                   "交易达成后登记成交记录，系统自动将物品标记为已售出。",
            "nav": "我的物品",
        },
        {
            "title": "求购意向",
            "subtitle": "设置预算范围、品类、新旧期望、校区偏好",
            "lines": [
                "买家发布求购意向，系统自动匹配符合条件的在售物品。",
            ],
            "tts": "求购意向页面。买家设置预算、品类、新旧程度和校区偏好，"
                   "系统通过智能匹配算法自动推荐符合条件的在售物品。",
            "nav": "求购意向",
        },
        {
            "title": "智能匹配",
            "subtitle": "四维加权评分（品类30%+价格30%+新旧20%+校区20%）双向推荐",
            "lines": [
                "从品类、价格、新旧、校区四维度加权评分，支持双向推荐。",
            ],
            "tts": "智能匹配是系统核心算法，从品类、价格、新旧程度和校区四个维度计算匹配得分，"
                   "支持双向推荐：既为买家推荐物品，也为卖家推荐潜在买家。",
            "nav": "智能匹配",
        },
        {
            "title": "消息中心",
            "subtitle": "买卖双方站内意向联系记录",
            "lines": [
                "买卖双方站内沟通，消息自动关联物品或求购意向。",
            ],
            "tts": "消息中心用于买卖双方的站内沟通，消息自动关联对应的物品或求购意向，"
                   "方便双方快速了解交易上下文。",
            "nav": "消息中心",
        },
        {
            "title": "评分记录",
            "subtitle": "按 ISBN 维度评分，查看评分统计",
            "lines": [
                "按 ISBN 评分 0-5 分，汇总展示平均评分和评分人数。",
            ],
            "tts": "评分记录页面。用户对已购书籍按 ISBN 进行零到五分评分，"
                   "系统汇总展示平均评分和评分人数，为其他买家提供参考。",
            "nav": "评分记录",
        },
        {
            "title": "个人资料",
            "subtitle": "维护昵称、学院与联系方式",
            "lines": [
                "维护昵称、学院、联系方式，学号不可修改。",
            ],
            "tts": "个人资料页面。用户维护昵称、学院和联系方式，"
                   "这些信息展示在物品卡片上，方便买卖双方建立联系。",
            "nav": "个人资料",
        },
        {
            "title": "创新亮点",
            "subtitle": "三级价格体系 | 四维匹配 | 双向推荐 | 数据闭环",
            "lines": [
                "三级价格体系、四维匹配算法、双向推荐、模型降级策略。",
                "核心指标：MAE=1.98 元，R²=0.855，训练样本 821 条。",
            ],
            "tts": "最后总结创新亮点。一是三级价格体系，通过算法提供数据驱动的定价参考。"
                   "二是四维加权匹配算法。三是双向推荐机制。四是模型降级策略。"
                   "核心指标方面，定价误差MAE不到两元，模型精度R²达到零点八五五。",
            "nav": None,
        },
        {
            "title": "感谢观看",
            "subtitle": "校园二手图书智能定价与交易匹配系统",
            "lines": [
                "感谢各位的聆听！欢迎提问与交流。",
            ],
            "tts": "以上就是我们的作品介绍，感谢各位老师的聆听！欢迎提问与交流。",
            "nav": None,
        },
    ]

    # ===== 生成语音 =====
    print("生成语音旁白...")
    audio_paths = []
    for i, sec in enumerate(sections):
        audio_path = os.path.join(AUDIO_DIR, f"{i:02d}.mp3")
        if not os.path.exists(audio_path):
            print(f"  生成: {sec['title'][:20]}...")
            try:
                gen_tts(sec["tts"], audio_path)
            except Exception as e:
                print(f"    TTS 失败: {e}")
                from moviepy import AudioClip
                silent = AudioClip(lambda t: 0, duration=5, fps=44100)
                silent.write_audiofile(audio_path, fps=44100, logger=None)
                silent.close()
        audio_paths.append(audio_path)

    # 获取每段音频时长
    audio_durations = []
    for ap in audio_paths:
        dur = get_audio_duration(ap)
        audio_durations.append(dur)
        print(f"  {os.path.basename(ap)}: {dur:.1f}s")

    total_audio = sum(audio_durations)
    print(f"语音总时长: {total_audio:.1f}s ({total_audio/60:.1f}min)")

    # ===== 启动 Streamlit =====
    print("\n启动 Streamlit...")
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    proc = subprocess.Popen(
        [sys.executable, "-m", "streamlit", "run", "app.py",
         "--server.port", str(PORT), "--server.headless", "true",
         "--server.address", "localhost", "--browser.gatherUsageStats", "false"],
        cwd=r"E:\claude code", env=env,
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    if not wait_st(60):
        print("启动超时")
        proc.terminate()
        return
    print("Streamlit 已启动")

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            ctx = browser.new_context(viewport={"width": W, "height": H}, locale="zh-CN")
            page = ctx.new_page()
            page.goto(BASE, wait_until="networkidle", timeout=30000)
            time.sleep(5)

            # 截取登录页
            print("截取: 登录页面")
            ss = os.path.join(SS_DIR, "00_login.png")
            page.screenshot(path=ss)
            add_overlay(ss, sections[2]["title"], sections[2]["subtitle"], sections[2]["lines"])

            # 执行登录
            print("执行登录...")
            page.locator('input[aria-label="学号"]').first.click()
            page.locator('input[aria-label="学号"]').first.fill("202600276725")
            time.sleep(0.3)
            page.locator('input[aria-label="密码"]').first.click()
            page.locator('input[aria-label="密码"]').first.fill("123456")
            time.sleep(0.3)
            page.locator('[data-testid="stFormSubmitButton"] button').first.click()
            time.sleep(12)
            page.wait_for_load_state("networkidle", timeout=20000)
            time.sleep(2)

            # 截取各页面
            for idx, sec in enumerate(sections):
                nav = sec["nav"]
                if nav is None or nav == "login":
                    continue
                print(f"截取: {nav}")
                try:
                    navigate_to(page, nav)
                except Exception as e:
                    print(f"  导航失败: {e}")
                    continue

                ss = os.path.join(SS_DIR, f"{idx:02d}_{nav}.png")
                page.screenshot(path=ss)
                add_overlay(ss, sec["title"], sec["subtitle"], sec["lines"])

            browser.close()

        # ===== 合成视频帧 =====
        print("\n合成视频帧...")
        frames = []
        for idx, sec in enumerate(sections):
            dur = audio_durations[idx]
            if dur < 4:
                dur = 4

            if sec["nav"] is None:
                slide_frames = make_slide(sec["title"], sec["subtitle"], sec["lines"], int(dur))
                frames.extend(slide_frames)
            else:
                if sec["nav"] == "login":
                    ss = os.path.join(SS_DIR, "00_login.png")
                else:
                    ss = os.path.join(SS_DIR, f"{idx:02d}_{sec['nav']}.png")
                if os.path.exists(ss):
                    img = Image.open(ss).convert("RGB")
                    frame = np.array(img)
                    for _ in range(int(dur * FPS)):
                        frames.append(frame)
                else:
                    slide_frames = make_slide(sec["title"], sec["subtitle"], sec["lines"], int(dur))
                    frames.extend(slide_frames)
            print(f"  {sec['title'][:15]}: {dur:.1f}s")

        # 合成视频（无声）
        print("\n编码视频...")
        video_clip = ImageSequenceClip(frames, fps=FPS)
        temp_video = os.path.join(SS_DIR, "temp_noaudio.mp4")
        video_clip.write_videofile(temp_video, fps=FPS, codec="libx264", audio=False, logger=None)
        video_clip.close()

        # 合并音频
        print("合并音频...")
        audio_clips = []
        for ap in audio_paths:
            try:
                ac = AudioFileClip(ap)
                audio_clips.append(ac)
            except:
                pass

        if audio_clips:
            final_audio = concatenate_audioclips(audio_clips)
            video_dur = len(frames) / FPS
            if final_audio.duration > video_dur:
                final_audio = final_audio.subclipped(0, video_dur)

            final_video = VideoFileClip(temp_video)
            final = final_video.with_audio(final_audio)
            final.write_videofile(OUTPUT, fps=FPS, codec="libx264", audio_codec="aac", logger=None)
            final.close()
            final_audio.close()
            os.remove(temp_video)
        else:
            os.rename(temp_video, OUTPUT)

        sz = os.path.getsize(OUTPUT) / 1024 / 1024
        print(f"\n视频已保存: {OUTPUT} ({sz:.1f}MB)")

    finally:
        print("关闭 Streamlit...")
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except:
            proc.kill()


if __name__ == "__main__":
    run()
