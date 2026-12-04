# مكتبة vasprun_xml للغة APL

مكتبة vasprun للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `vasprun`.

## التثبيت

```
عمار مكتبة تحميل vasprun_xml
```

أو من داخل مشروعك:

```apl
استورد vasprun
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `vasprun`، فلازم تكون متسطبة:

```
pip install vasprun-xml
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 41، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاسبرون_IR_IR` | `vasprun.IR.IR` | دالة |
| `فاسبرون_IR_IR_شو` | `vasprun.IR.IR.show` | دالة |
| `فاسبرون_IR_كومبوت_يبسيلون_حسب_موديس` | `vasprun.IR.compute_epsilon_by_modes` | دالة |
| `فاسبرون_سمير_بيانات` | `vasprun.smear_data` | دالة |
| `فاسبرون_فاسبرون` | `vasprun.vasprun` | دالة |
| `فاسبرون_فاسبرون_اسيجن_نوع` | `vasprun.vasprun.assign_type` | دالة |
| `فاسبرون_فاسبرون_بارس_اري` | `vasprun.vasprun.parse_array` | دالة |
| `فاسبرون_فاسبرون_بارس_اسم_اري` | `vasprun.vasprun.parse_name_array` | دالة |
| `فاسبرون_فاسبرون_بارس_باراميتيرس` | `vasprun.vasprun.parse_parameters` | دالة |
| `فاسبرون_فاسبرون_بارس_باندباث` | `vasprun.vasprun.parse_bandpath` | دالة |
| `فاسبرون_فاسبرون_بارس_بروجيكتيد` | `vasprun.vasprun.parse_projected` | دالة |
| `فاسبرون_فاسبرون_بارس_بورن_تشج` | `vasprun.vasprun.parse_born_chg` | دالة |
| `فاسبرون_فاسبرون_بارس_دوس` | `vasprun.vasprun.parse_dos` | دالة |
| `فاسبرون_فاسبرون_بارس_دينمات` | `vasprun.vasprun.parse_dynmat` | دالة |
| `فاسبرون_فاسبرون_بارس_ف` | `vasprun.vasprun.parse_v` | دالة |
| `فاسبرون_فاسبرون_بارس_فاري` | `vasprun.vasprun.parse_varray` | دالة |
| `فاسبرون_فاسبرون_بارس_فاري_بيماتجين` | `vasprun.vasprun.parse_varray_pymatgen` | دالة |
| `فاسبرون_فاسبرون_بارس_فاسبكسمل` | `vasprun.vasprun.parse_vaspxml` | دالة |
| `فاسبرون_فاسبرون_بارس_فينالبوس` | `vasprun.vasprun.parse_finalpos` | دالة |
| `فاسبرون_فاسبرون_بارس_كالكولاتيون` | `vasprun.vasprun.parse_calculation` | دالة |
| `فاسبرون_فاسبرون_بارس_كبوينتس` | `vasprun.vasprun.parse_kpoints` | دالة |
| `فاسبرون_فاسبرون_بارس_كومبوسيتيون` | `vasprun.vasprun.parse_composition` | دالة |
| `فاسبرون_فاسبرون_بارس_ي_تاج_كوليكتيون` | `vasprun.vasprun.parse_i_tag_collection` | دالة |
| `فاسبرون_فاسبرون_بارس_يجينفالوي` | `vasprun.vasprun.parse_eigenvalue` | دالة |
| `فاسبرون_فاسبرون_بلوت_باند` | `vasprun.vasprun.plot_band` | دالة |
| `فاسبرون_فاسبرون_بلوت_دوس` | `vasprun.vasprun.plot_dos` | دالة |
| `فاسبرون_فاسبرون_جلب_باند_جاب` | `vasprun.vasprun.get_band_gap` | دالة |
| `فاسبرون_فاسبرون_جلب_باندس` | `vasprun.vasprun.get_bands` | دالة |
| `فاسبرون_فاسبرون_جلب_بوتكار` | `vasprun.vasprun.get_potcar` | دالة |
| `فاسبرون_فاسبرون_جلب_دوس` | `vasprun.vasprun.get_dos` | دالة |
| `فاسبرون_فاسبرون_جلب_فبم` | `vasprun.vasprun.get_vbm` | دالة |
| `فاسبرون_فاسبرون_جلب_فورمولا` | `vasprun.vasprun.get_formula` | دالة |
| `فاسبرون_فاسبرون_جلب_كبم` | `vasprun.vasprun.get_cbm` | دالة |
| `فاسبرون_فاسبرون_جلب_يليمينت` | `vasprun.vasprun.get_element` | دالة |
| `فاسبرون_فاسبرون_شو_يجينفالويس_حسب_باند` | `vasprun.vasprun.show_eigenvalues_by_band` | دالة |
| `فاسبرون_فاسبرون_قاموس_كلين` | `vasprun.vasprun.dict_clean` | دالة |
| `فاسبرون_فاسبرون_يجينفالويس_حسب_باند` | `vasprun.vasprun.eigenvalues_by_band` | دالة |
| `فاسبرون_فاسبرون_يكسبورت_بوسكار` | `vasprun.vasprun.export_poscar` | دالة |
| `فاسبرون_فاسبرون_يكسبورت_كبوينتس` | `vasprun.vasprun.export_kpoints` | دالة |
| `فاسبرون_فاسبرون_يكسبورت_ينكار` | `vasprun.vasprun.export_incar` | دالة |
| `فاسبرون_ونيتس` | `vasprun.units` | دالة |
