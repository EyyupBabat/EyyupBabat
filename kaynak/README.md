# Açılış ekranının kaynağı

`hero.py`, isim ve 175 dilde selamdan oluşan animasyonu tek bir SVG dosyası olarak üretir. Hareketlerin tamamı CSS ile yapılır;
yazılar yola çevrildiği için ziyaretçide o dilin fontu olmasa da doğru görünür.

```bash
./calistir.sh hero.py ../assets/merhaba-ince.svg
./calistir.sh avatar.py ../assets/avatar.png
```

Gerekenler: `uv`, `/usr/share/fonts/noto` altında Noto fontları ve `fontlar/` klasöründe
[Google Fonts](https://github.com/google/fonts)'tan `NotoSansSC.ttf`, `NotoSansKR.ttf`, `JetBrainsMono.ttf`.

Diller ve selamlar `diller.py` içindedir. Teknoloji simgeleri: [skill-icons](https://github.com/tandpfun/skill-icons), [devicon](https://github.com/devicons/devicon).
