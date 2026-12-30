# DreaMeliško

Hlasový balík pre robotický vysávač Dreame. Namiesto slušného hlasu ti nadáva Meliško. Root netreba.

> Obsahuje vulgarizmy. Pri deťoch a svokre na vlastné riziko.

## Kompatibilita

| Model | Označenie |
|---|---|
| Dreame Z10 Pro | `dreame.vacuum.p2028` |
| Dreame L10 Pro | `dreame.vacuum.p2029` |
| Dreame D9 | `dreame.vacuum.p2009` |
| Dreame D9 Pro | `dreame.vacuum.p2187` |
| Dreame W10 | `dreame.vacuum.p2027` |

Overené porovnaním balíkov, na vysávači zatiaľ neskúšané.

## Ukážky

🔇 Zvuk zapneš ikonou reproduktora v prehrávači.

<table>
<tr>
<td width="50%">

https://github.com/user-attachments/assets/17357cfa-72c8-4ed5-a6c6-07116fce0415

</td>
<td width="50%">

https://github.com/user-attachments/assets/371981a4-2454-41cd-8938-ef2d95eedd95

</td>
</tr>
<tr>
<td width="50%">

https://github.com/user-attachments/assets/93d13eea-126a-4f5b-8bf2-e925c4ee673b

</td>
<td width="50%">

https://github.com/user-attachments/assets/e135dadd-d7eb-4654-8be7-557bde367467

</td>
</tr>
<tr>
<td width="50%">

https://github.com/user-attachments/assets/44b121a8-ba3d-49a4-b042-e8c7e4f5917c

</td>
<td width="50%">

https://github.com/user-attachments/assets/4ba91864-5191-4f16-b073-519dd183b5e2

</td>
</tr>
</table>

155 hlásení: 79 skutočných nahrávok, zvyšok je syntetický hlas.

## Inštalácia

Vysávač si balík stiahne sám priamo z GitHubu. Vyber si jeden spôsob.

### Home Assistant

S integráciou [dreame-vacuum](https://github.com/Tasshack/dreame-vacuum) spusti v Nástrojoch pre vývojárov akciu:

```yaml
action: dreame_vacuum.vacuum_install_voice_pack
target:
  entity_id: vacuum.TVOJ_VYSAVAC
data:
  lang_id: "ML"
  url: "https://raw.githubusercontent.com/l33tpug/DreaMelisko/main/dist/dreamelisko.tar.gz"
  md5: "e4a595d79d2c599054215c66c27a1dfc"
  size: 5290018
```

### Valetudo

Robot Settings → Misc Settings → Voice packs:

| Pole | Hodnota |
|---|---|
| URL | `https://raw.githubusercontent.com/l33tpug/DreaMelisko/main/dist/dreamelisko.tar.gz` |
| Language Code | `ML` |
| Hash | `e4a595d79d2c599054215c66c27a1dfc` |
| File size | `5290018` |

### Windows

Treba [Python 3](https://www.python.org/downloads/) a [token vysávača](https://github.com/PiotrMachowski/Xiaomi-cloud-tokens-extractor) z aplikácie Xiaomi Home. V PowerShelli:

```powershell
pip install python-miio
irm https://raw.githubusercontent.com/l33tpug/DreaMelisko/main/nainstaluj.py -OutFile nainstaluj.py
python nainstaluj.py --ip IP_VYSAVACA --token TOKEN
```

### Linux

```bash
pip install python-miio
curl -O https://raw.githubusercontent.com/l33tpug/DreaMelisko/main/nainstaluj.py
python3 nainstaluj.py --ip IP_VYSAVACA --token TOKEN
```

## Návrat k pôvodnému hlasu

V aplikácii vysávača vyber iný jazyk hlasu.
