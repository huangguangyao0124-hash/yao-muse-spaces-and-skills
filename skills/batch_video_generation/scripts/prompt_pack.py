#!/usr/bin/env python3
"""Build a batch-video prompt pack from a storyboard JSON file.

Usage: prompt_pack.py storyboard.json > prompt-pack.md

Storyboard format:
{
  "title": "新疆牛马风光",
  "aspect": "16:9",
  "mode": "seamless",            // or "separate"
  "style_anchor": "人物、服装、场景、光线、画风，一字不差拼进每条提示词",
  "shots": [
    {"scene": "...", "action": "0-3秒...；3-6秒...；6-10秒...",
     "camera": "...", "dialogue": "", "sound": "..."}
  ]
}
"""
import json
import sys


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    with open(sys.argv[1], encoding="utf-8") as f:
        board = json.load(f)

    shots = board["shots"]
    aspect = board.get("aspect", "9:16")
    mode = board.get("mode", "separate")
    anchor = board["style_anchor"].strip()
    rounds = (len(shots) + 5) // 6

    print(f"# {board.get('title', '未命名')} · 批量视频提示词包\n")
    print(f"- 镜头：{len(shots)} 个 × 约10秒 = 约{len(shots) * 10}秒，"
          f"分 {rounds} 轮生成（每轮最多6条）")
    print(f"- 画幅：{aspect}；衔接模式："
          f"{'无缝尾帧接力' if mode == 'seamless' else '独立场景切镜'}")
    print(f"- 风格锚（每条提示词逐字带上）：{anchor}\n")

    for i, shot in enumerate(shots, 1):
        print(f"## 镜头 {i:02d}（{(i - 1) * 10}-{i * 10}秒）\n")
        print("```text")
        print(f"{aspect}，10秒。{anchor}")
        if mode == "seamless" and i > 1:
            print(f"以镜头{i - 1:02d}的真实尾帧为首帧参考，机位、服装、"
                  "光线不变，只让动作继续。")
        print(f"场景：{shot['scene']}")
        print(f"动作：{shot['action']}")
        print(f"运镜：{shot.get('camera', '固定机位，轻微手持感')}")
        dialogue = shot.get("dialogue", "").strip()
        if dialogue:
            print(f"台词只说这一句：「{dialogue}」，不加别的台词。")
        else:
            print("无对白。")
        print(f"声音：{shot.get('sound', '保留自然环境音，无背景音乐')}。"
              "无字幕、无水印、不换脸、不换装、不残影、不刻意表演。")
        print("```\n")

    print("## 检查清单\n")
    print("- [ ] 每段时长约10秒，总时长与镜头数对得上（ffprobe 核对）")
    print("- [ ] 每个接缝抽前后帧对比，人物/服装/光线不跳")
    print("- [ ] 台词只说了写死的那句，没有模型自己加戏")
    print("- [ ] 不合格镜头重抽，不用转场遮接缝")
    print("- [ ] 单段和拼接版都交付；发布时标注 AI生成")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
