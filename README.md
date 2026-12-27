# CarQ

A one-page app that ranks petrol cars sold in India under ₹30 lakh by safety, running cost, price, power and what's inside. The page itself needs no server or database. The optional question box uses a small server in `worker/`.

## Run it in Codespaces

1. On the repository page, choose **Code**, then **Codespaces**, then **Create codespace on main**.
2. The app builds and starts by itself on port 8000, and a preview opens.

## Put it live with GitHub Pages

1. Open **Settings**, then **Pages**.
2. Under **Source**, choose **Deploy from a branch**.
3. Choose `main` and `/ (root)`, then **Save**.

## Change it

- `src/data.json` holds the cars, trims and estimates.
- `src/world.json` holds starting prices for the USA, UK, China, Japan and India, with the exchange rates used.
- `src/template.html` holds the page and its code.
- Run `python3 build.py` after any change, then commit `index.html` too. Pages serves that file.

## Data and credit

The LICENSE file covers the code only. The data has its own terms:

- Prices, trims and features: Data: [VariantWise](https://variantwise.com), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), adapted. Keep this credit.
- Crash results: Bharat NCAP and Global NCAP. Body shell: Global NCAP, as reported by Autocar India.
- Mileage, fuel, maintenance and insurance costs are estimates, not quotes. Prices are from December 2026.
- Car photos: linked from Wikimedia Commons under Creative Commons licences or CC0. Each photo's author and licence is in the `ph` field of `src/data.json` and shown in the app. Keep these credits.
- Pictures in `img/` are generic drawings for cars with no free photo. They don't show a real model.
- Worldwide prices: Car Fact Sheet (USA), Auto Express and Carwow (UK), CARQUNO, Kakaku.com, car-repo.jp and other car sites (Japan), PyLab.me's Autohome data, CC BY 4.0 (China), and VariantWise, CC BY 4.0 (India). The data behind the China list was collected from Autohome, whose own terms may apply. Check each source's terms before commercial use.

## USA finder

- Crash stars: NHTSA. Fuel economy: EPA. Both read from Car Fact Sheet, December 2026.
- Safety awards: IIHS 2026 Top Safety Pick list.
- Maintenance, tyres, repairs and insurance: AAA Your Driving Costs 2026, averages by size group.
- Power and cabin features are not included for US cars yet.

## Japan finder

- Crash stars: JNCAP (NASVA), tests from 2020 on, collected from press and maker reports. Where only points were published, 4 stars is worked out and marked as such.
- Fuel: official WLTC figure of each car's best version, from CarScale, December 2026. Where the cheapest version is petrol only, the 5-year total is a little low, and the app says so.
- Petrol: 175 yen a litre, national average on 21 December 2026.
- Tax, insurance, repairs: group averages from carinsurance.jp, with compulsory insurance at the November 2026 rate.
- Not included yet: power and cabin features.

## UK finder

- Crash stars: Euro NCAP, from its own releases, press reports and Wikipedia. Tests from 2019 or earlier are expired, so the score takes 20 points off. Cars with conflicting or no results are not ranked.
- Fuel: official WLTP figures, mostly VCA data of September 2026 through UK Motoring. Where petrol and hybrid versions are both known, the sums use the petrol figure.
- Petrol: 148.3 pence a litre, UK average on 21 December 2026.
- Costs: UK averages for every car. Insurance 562 pounds a year, servicing and repairs 500 pounds a year, two MOT tests, 2026/27 car tax.

## China finder

- Crash results: C-NCAP stars, or C-IASI (insurers' test) grades for the people inside, collected from Wikipedia, the testers' releases and Chinese press reports. China publishes no single list we could read. Some results are for the electric version of a car, and the app says so.
- Fuel: official WLTC figures from Autohome and Chinese press reports, December 2026. For plug-in cars it is the figure with an empty battery.
- Petrol: 7.86 yuan a litre, national average for 92 petrol on 26 December 2026.
- Costs: averages by price group from an Autohome 2026 survey. The price limits of each group and the 400 yuan yearly vehicle tax are our estimates. Purchase tax is not included.
- Only 19 cars have both a crash result and a fuel figure, so only those are ranked.

## Best brands

- Country view: the average score of a brand's ranked cars. A brand needs at least two.
- Global view: each car is compared only with ranked cars in its own country. The number is how many of 100 rivals the brand's average car beats. A brand needs at least four ranked cars in two or more countries.
- Reliability is a brand's place in owner surveys, where 80 means it did better than 80 of 100 other brands in the survey. It makes up a quarter of the score by default. USA: average of J.D. Power 2026 (cars three years old) and Consumer Reports (December 2026). UK: What Car? (cars up to five years old). Japan: J.D. Power 2025 (new cars, first year or so only).
- India has no recent survey we could trust, and China's survey publishes only its best brands, so reliability is not scored there. India uses service reach and resale value instead. The Global view uses the USA, UK and Japan surveys.
- The survey figures belong to their publishers. Check their terms before commercial use.
- Service and resale value are covered for India only.

## India service and warranty

- Best brands for India uses service reach and resale value instead of reliability. For service, three quarters is the number of service centres listed on ZigWheels (December 2026), one quarter is the standard petrol car warranty. The points per warranty length are our own.
- The ZigWheels list may be incomplete, above all for Mahindra. Makers' own counts are shown in the brand details but not scored, because some include showrooms or mobile vans.
- It measures reach, not service quality.

## India resale value

- Source: Autocar India and Spinny, Used Car Study 2026: petrol cars sold by Spinny in nine cities, January to August 2025. The study belongs to its publishers. Check their terms before commercial use.
- Figures are the share of the first on-road price kept after 1 to 5 years. They are a dealer's selling prices, so an owner gets less.
- Where no 5-year-old cars were counted, the app takes off the average drop of the other cars and marks it as an estimate.
- Brand score: average 3-year figure of the brand's petrol cars, with 55% scored as 0 and 75% as 100. Service and resale share the same part of the brand score equally.

## India road tax

One rate on the whole ex-showroom price, petrol cars in a person's own name, checked December 2026:

| State | Rates | Extra |
|---|---|---|
| Karnataka | 13% to 5 lakh, 14% to 10, 17% to 20, 18% above | 11% cess on the tax, Rs 1,000 |
| Delhi | 4% to 6 lakh, 7% to 10, 10% above | parking charge Rs 2,000 or 4,000 |
| Maharashtra | 11% to 10 lakh, 12% to 20, 13% above | 2% cess on the tax |
| Tamil Nadu | 12% to 5 lakh, 13% to 10, 18% to 20, 20% above | Rs 2,250 road safety tax |

All add about Rs 1,500 for registration, number plate and FASTag. Rates are in `ROAD` in `src/template.html`.

## Logo

The Q is a speedometer with the needle as its tail. The files are in `icons/`; `icons/make_icons.py` draws them (needs Playwright).

## Share links

`#in/maruti-suzuki-swift.zxi-manual-1197-82` opens one car, and up to three separated by `/` open a comparison. The first part is the country: in, us, uk, cn or jp. Scores and totals use the reader's own settings.

## Ask CarQ

A question box for India, and an "Explain in plain words" button on comparisons. Claude turns the question into filters and words the reasons. The app does the filtering, scores and sums.

- The Claude API key can't go in this public page, so `worker/` holds a small Cloudflare Worker that keeps it. Setup is in `worker/README.md`.
- `ASK` in `src/template.html` is the Worker's address. The box and the button show only when that server answers with `"key":true`. Set `ASK` to an empty string to switch them off.
- Text from Claude is dropped if it contains a number that is not in the figures it was given or in the question. Other mistakes are still possible, and the page says so.
