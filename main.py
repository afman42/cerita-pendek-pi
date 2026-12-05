"""Write one original Indonesian short story as deterministic UTF-8 text."""

import os
from pathlib import Path


text = (
    "Di kios jahit bayangan, Nenek memasukkan benang hitam ke lubang jarum. "
    "Bayangan payung berlubang tergantung di dinding.\n\n"
    "Sore itu, Lila pulang dengan bayangan koyak. Tangan bayangannya tersangkut "
    "di bawah pintu bus sekolah; sobekannya tertinggal di jalan. Ia meletakkan "
    "telapak kecil di lantai. Bayangannya berhenti di pergelangan.\n\n"
    "Nenek membuka kaleng biskuit. Di dalamnya terlipat bayangan Ibu: "
    "kepangnya menyentuh pinggang, seperti dalam foto berpita hitam di meja. "
    "Lila meraih kaleng itu. Nenek menahan guntingnya.\n\n"
    "Lila menggeleng ketika Nenek menunjuk tangan bayangan perempuan itu. "
    "Ia membentangkan seluruh lipatannya, lalu menaruh tangan bayangannya "
    "di telapak sang perempuan. Nenek mengangguk dan mulai menjahit.\n\n"
    "Pagi berikutnya, Lila berjalan ke halte. Nenek melambai dari kios. "
    "Di tembok sepanjang gang, bayangan perempuan berkepang berjalan "
    "menggandeng Lila. Tangan Lila yang kosong berayun pelan."
)


def main():
    assert 1 <= len(text) <= 1000 and text.strip()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    with (output_dir / "entry.txt").open("w", encoding="utf-8", newline="") as output:
        output.write(text)


if __name__ == "__main__":
    main()
