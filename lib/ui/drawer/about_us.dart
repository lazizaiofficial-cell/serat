//
//  about_us.dart
//  Created on 2023 28 November.
//  Copyright © husen-hn Github
//  Developed by 2023 Hossein HassanNejad.
//
import 'package:auto_route/auto_route.dart';
import 'package:flutter/material.dart';
import 'package:serat/services/helper/l10n/app_local.dart';
import 'package:serat/services/helper/serat_font.dart';
import 'package:serat/services/helper/serat_icon.dart';

@RoutePage(name: 'AboutUsRoute')
class AboutUs extends StatelessWidget {
  const AboutUs({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color.fromRGBO(250, 250, 250, 1),
      appBar: AppBar(
        title: Text(
          'درباره ما',
          style: TextStyle(
              fontFamily: SeratFont.bZar.name,
              fontWeight: FontWeight.w900,
              fontSize: 20),
        ),
        shadowColor: Colors.transparent,
        leading: IconButton(
            icon: Image.asset(
              SeratIcon.backRTL.name,
              height: 16,
              color: const Color.fromRGBO(135, 137, 163, 1),
            ),
            onPressed: () {
              context.router.maybePop();
            }),
      ),
      body: Center(
        child: ListView(
          physics: const BouncingScrollPhysics(),
          padding: const EdgeInsets.symmetric(horizontal: 20.0),
          children: [
            const SizedBox(height: 20),
            Text(
              "${'app_name'.tr(context)} اپلیکیشن تلاوت و ختم قرآن به همراه مقالات نمازی",
              textAlign: TextAlign.right,
              style: TextStyle(fontFamily: SeratFont.bZar.name, fontSize: 20),
            ),
            const SizedBox(height: 40),
            Container(
                padding: const EdgeInsets.all(10.0),
                decoration: BoxDecoration(
                    borderRadius: BorderRadius.circular(10),
                    color: Colors.grey[850]),
                width: MediaQuery.of(context).size.width,
                height: MediaQuery.of(context).size.width,
                child: _copyRightView()),
          ],
        ),
      ),
    );
  }

  Widget _copyRightView() {
    return Directionality(
      textDirection: TextDirection.ltr,
      child: ListView(
        physics: const BouncingScrollPhysics(),
        padding: const EdgeInsets.symmetric(horizontal: 20.0),
        children: const [
          Text(
            "Copyright © 2024 Hossein HassanNejad (Original Author)",
            textAlign: TextAlign.center,
            style: TextStyle(color: Colors.white),
          ),
          SizedBox(height: 20),
          Text(
            "Copyright © 2026 Erfan Barzegari (for modifications and new contributions)",
            textAlign: TextAlign.center,
            style: TextStyle(color: Colors.white),
          ),
          SizedBox(height: 20),
          Text(
            "This application incorporates code licensed under the MIT License.",
            textAlign: TextAlign.center,
            style: TextStyle(color: Colors.white),
          ),
          SizedBox(height: 40),
          Text(
            "Ul & Icons: @tanvir_ux",
            textAlign: TextAlign.center,
            style: TextStyle(color: Colors.white),
          ),
          SizedBox(height: 20),
          Text(
            "Quran Package: MIT License",
            textAlign: TextAlign.center,
            style: TextStyle(color: Colors.white),
          ),
          SizedBox(height: 20),
          Text(
            "fonts are licensed under the Open Font License.",
            textAlign: TextAlign.center,
            style: TextStyle(color: Colors.white),
          ),
        ],
      ),
    );
  }
}
