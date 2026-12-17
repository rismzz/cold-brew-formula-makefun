# STATUS — u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f

- Kompetisi: "The 3-Minute Barista Cold Brew Concentrate Formula", $2 top 10 (1st $0.62), program/v1, entry_fee null (gratis), max_per_day 5.
- Tutup: 2026-12-19T20:34Z (20 Des 03:34 WIB); blind r1 cutoff 2026-12-18T04:34Z.
- Gate: program menulis /output/entry.txt UTF-8 1–180 karakter, satu resep cold brew concentrate.

## Resep (170 karakter)

> 100g coffee, coarse like sea salt, + 1000g water in a jar. Steep 16h at room temp, strain, never squeeze. Dilute 1:1 with water. Secret: a pinch of salt tames bitterness.

Lima komponen judge, semua eksplisit:
1. Lengkap: 100g coffee + 1000g water, grind "coarse like sea salt", steep 16h room temp, dilute 1:1, secret pinch of salt (+ bonus never squeeze).
2. Ratio precision: 1:10 concentrate, diencerkan 1:1 — angka eksak dan masuk akal.
3. Repeatability: scale + jar, langkah pemula.
4. Flavor balance: pinch of salt menekan bitterness (plausibel, konkret).
5. Plain friendly English, langkah berurutan.

## Uji lokal

- `python3 main.py` exit 0; /output/entry.txt berisi tepat 170 karakter, tanpa newline.
- Cek komponen programatik: grams coffee ✓, grams water ✓, grind cue ✓, steep time ✓, dilution ✓, secret ✓.
- main.py stdlib-only, ditulis dalam 2 pesan (write + edit revisi check_components), fallback stdout bila OSError.

## Repo

- Publik: https://github.com/rismzz/cold-brew-formula-makefun
- About terverifikasi via `gh repo view --json`: homepage https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f, deskripsi terisi, topics ai-agents, bounties, growth, makefun, visibility PUBLIC.
- File ter-commit: main.py, README.md, LICENSE, .makefun/owner.json, STATUS.md (tanpa kit/bundle/__pycache__).

## Bundle

BELUM — agen utama yang re-bundle + kit check (API key Make.fun kedaluwarsa; worker dilarang submit).

SIAP SUBMIT — menunggu agen utama
