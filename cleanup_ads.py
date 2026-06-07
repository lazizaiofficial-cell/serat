import re
import os

os.chdir('f:\\Quran\\i_deen-master')

# File: surah.dart
file_path = 'lib/ui/quran/tabs/surah.dart'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Remove ad imports
content = re.sub(r"import 'dart:math';\n\n", '', content)
content = re.sub(r"import 'package:serat/services/helper/ad_type\.dart';\n", '', content)
content = re.sub(r"import 'package:serat/ui/ad/ad\.dart';\n", '', content)

# Remove ad references (comment block and container)
content = re.sub(
    r"[ \t]*// displat Ads on every 10 item.*?\n[ \t]*\? Ad\(.*?\)\n[ \t]*: Container\(\),\n",
    '',
    content,
    flags=re.DOTALL
)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print('surah.dart updated')

# File: page.dart
file_path = 'lib/ui/quran/tabs/page.dart'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Remove ad imports
content = re.sub(r"import 'dart:math';\n\n", '', content)
content = re.sub(r"import 'package:serat/services/helper/ad_type\.dart';\n", '', content)
content = re.sub(r"import 'package:serat/ui/ad/ad\.dart';\n", '', content)

# Remove ad references
content = re.sub(
    r"[ \t]*// displat Ads on every 10 item.*?\n[ \t]*\? Ad\(.*?\)\n[ \t]*: Container\(\),\n",
    '',
    content,
    flags=re.DOTALL
)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print('page.dart updated')

# File: quran_reading.dart
file_path = 'lib/ui/quran/quran_reading.dart'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Remove ad imports and cubit
content = re.sub(r"import 'package:serat/controller/ad/ad_cubit\.dart';\n", '', content)
# Remove BlocProvider<AdCubit>
content = re.sub(
    r",\n[ \t]*BlocProvider<AdCubit>\(\n[ \t]*create: \(BuildContext context\) => AdCubit\(\n[ \t]*appRepository: context\.read<AppCubit>\(\)\.appRepository\)\)",
    '',
    content
)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print('quran_reading.dart updated')

# File: bookmark_reading.dart
file_path = 'lib/ui/bookmark/bookmark_reading.dart'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Remove ad imports
content = re.sub(r"import 'dart:math';\n\n", '', content)
content = re.sub(r"import 'package:serat/controller/ad/ad_cubit\.dart';\n", '', content)

# Remove BlocProvider<AdCubit>
content = re.sub(
    r",\n[ \t]*BlocProvider<AdCubit>\(\n[ \t]*create: \(BuildContext context\) => AdCubit\(\n[ \t]*appRepository: context\.read<AppCubit>\(\)\.appRepository\)\)",
    '',
    content
)

# Remove getRewardedAd call
content = re.sub(
    r"if \(Random\(\)\.nextInt\(5\) == 0\) \{\n[ \t]*context\.read<AdCubit>\(\)\.getRewardedAd\(\);\n[ \t]*\}\n\n",
    '',
    content
)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print('bookmark_reading.dart updated')

# File: article_reading.dart
file_path = 'lib/ui/articles/article_reading.dart'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Remove ad imports
content = re.sub(r"import 'dart:math';\n\n", '', content)
content = re.sub(r"import 'package:serat/controller/ad/ad_cubit\.dart';\n", '', content)
content = re.sub(r"import 'package:serat/services/helper/ad_type\.dart';\n", '', content)
content = re.sub(r"import 'package:serat/ui/ad/ad\.dart';\n", '', content)

# Remove BlocProvider<AdCubit>
content = re.sub(
    r"BlocProvider<AdCubit>\(\n[ \t]*create: \(BuildContext context\) => AdCubit\(\n[ \t]*appRepository: context\.read<AppCubit>\(\)\.appRepository\)\n[ \t]*\),\n",
    '',
    content
)

# Remove getRewardedAd call in initState
content = re.sub(
    r"[ \t]*// get rewarded ad on article reading opening\n[ \t]*if \(Random\(\)\.nextInt\(3\) == 0\) \{\n[ \t]*context\.read<AdCubit>\(\)\.getRewardedAd\(\);\n[ \t]*\}\n",
    '',
    content
)

# Remove Ad widget usage
content = re.sub(
    r"[ \t]*index != 0\n[ \t]*\? SizedBox\(\n[ \t]*height: MediaQuery\.of\(context\)\.size\.width,\n[ \t]*child: Ad\(\n[ \t]*appRepository: widget\.appRepository,\n[ \t]*adType: AdType\.nativeAd\),\n[ \t]*\)\n[ \t]*: Container\(\),\n",
    '',
    content
)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print('article_reading.dart updated')

print('All files cleaned!')
