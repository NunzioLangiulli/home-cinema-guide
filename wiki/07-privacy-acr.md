# Privacy: ACR and smart TVs

> What a smart TV can tell its maker about you, how to stop it, and what the law says in Europe and in the US. Every source is assessed in the [bibliography](../sources/bibliography.md); the labels are explained in the [README](../README.md#how-to-read-the-reliability-labels).

## What to do

Choose how far you want to go. Each level adds to the one before.

| Effort | What to do | What it solves |
|---|---|---|
| **5 minutes** | In the TV menus, turn off content recognition, personalized ads, the voice wake word and HbbTV | Most of the tracking by the maker, on many brands. Apps keep [their own](#apps) |
| **15 minutes** | Move the TV to your router's **guest network** | The TV can no longer see your phones, computers and network drives |
| **For good** | Keep the TV **offline** and watch through an external box | The TV sends nothing at all, whatever its menus say |

**The 5-minute level, step by step:**

1. During the first setup, accept only the terms marked as **mandatory**. Beware of "select all" buttons.
2. Find **content recognition (ACR)** in the privacy menu and turn it off. It rarely goes by that name: see the [menu names by brand](../settings/names-by-brand.md#privacy-content-recognition-acr).
3. Turn off **personalized ads**, and delete or reset the **advertising ID** if the TV has one.
4. If you never use voice control, turn off the **wake word** or the microphone switch.
5. In Europe, turn off **HbbTV**, the "press the red button" service of TV channels. You lose the channels' interactive extras. [Why](#hbbtv-the-red-button).
6. After every update, **check again**. Menus move, and new terms can appear.

⚠️ **On Samsung, Vizio and Roku the switch may not be enough.** A 2026 study still found tracking traffic after opting out ([results](#does-turning-it-off-work)). With those brands, consider the offline level.

![Three ways to connect a TV. On the main network it reaches the internet and your other devices, on a guest network only the internet, offline neither of the two: a box connected to it goes online instead](../assets/charts/tv-network.svg)

A simplified drawing. Two practical notes:

- **Guest network:** casting from a phone on the main network usually stops working. Connect the phone to the guest network when you need it ([CleanYourTV](https://cleanyour.tv/not-android)).
- **Offline TV:** unplug the network cable and delete the saved Wi-Fi in the TV's menu. Roku TVs need the internet once, to activate ([CleanYourTV](https://cleanyour.tv/not-android)). A box such as an Apple TV, a Google TV player or a console brings the apps back. The box has its own privacy settings, so check those too. An offline TV also gets no updates and no HbbTV.

## CleanYourTV: the community project to follow

[**CleanYourTV**](https://cleanyour.tv/) ([GitHub](https://github.com/Gathin23/cleanyourtv), MIT license) is our main practical reference. Follow its steps for your TV: menus change faster than this page. It started in October 2026 and lists tested setups for **568 TV models from 156 brands** (checked 2026-12-30).

| Your TV | What it offers |
|---|---|
| **Samsung, LG, Roku, Vizio, Hisense VIDAA, Fire TV** | A [step-by-step guide](https://cleanyour.tv/not-android) with the remote. Nothing to install, and every step can be undone. Three levels: menus, guest network, DNS blocking |
| **Android TV and Google TV** (Sony, TCL, Xiaomi, some Philips and Hisense…) | A computer connects to the TV and switches off tracking and ad apps. They are disabled, not deleted, and one command brings them back |

**DNS blocking** means that your network refuses to look up the addresses of known tracking servers. It helps, but it only stops the servers on the list. The authors of the 2026 study [below](#does-turning-it-off-work) publish a short [list of ACR servers](https://github.com/IlgarNEU/Watching-the-Watchers/tree/main/Blocklist). In their lab, blocking them did not disturb the TVs.

⚠️ **Before you use the Android method:**

- It needs **network debugging (ADB)**, a developer mode that lets a computer control the TV. The project warns that the connection is not encrypted and that on some TVs any device on your network could use it. **Turn it off when you finish.**
- Its quick start lets an **AI coding assistant** run commands on your TV. Read the [instructions it follows](https://github.com/Gathin23/cleanyourtv/blob/main/PROMPT.md) first, and keep the backup it makes.
- **Updates can bring the apps back.** The project has a script to check. Changing the software may also affect your warranty.
- **Watch out for copies.** The project says that cleanyourtv.com, clean-your-tv.net and apps in the app stores are not its own.

💬 Our view: open code, reversible steps, honest limits and advice against rooting the TV make it a good reference. It is still a young community project, not an independent test.

## What ACR is

**ACR** (automatic content recognition) is a function that works out what you are watching. The idea is the one behind the app Shazam. The TV reduces a moment of picture or sound to a short code, the **fingerprint**. A server compares it with a library of known programs.

![How content recognition works. The TV turns picture or sound into a fingerprint. The fingerprint, the TV's ID, the time, the input and your internet address go to a server, which finds the title and adds it to a viewing history](../assets/charts/acr-flow.svg)

Simplified. What goes out is taken from [LG's own description](https://www.lg.com/global/newsroom/news/statements/statement-understanding-privacy-on-lg-smart-tvs/) and from the [messages of a Hisense TV](https://github.com/gwerneckp/vidaa-tv-spyware), read by a researcher. Other brands encrypt theirs, so nobody outside can read the details.

Three things to know:

- **It works on HDMI too**, on most brands. The TV looks at what it shows, wherever it comes from: a set-top box, a console, a disc player. Samsung's ad division sells this as recognition "at the glass level" ([guide for advertisers](https://iabcanada.com/wp-content/uploads/2022/09/Samsung-Ads-ACR-Guide-CA.pdf)). In a 2026 test only Roku and Vizio left HDMI alone.
- **It is not the microphone.** Some brands use the picture, others the sound the TV itself is playing.
- **The fingerprint does not contain the film.** What matters is the result: a list of what your household watches, and when.

<details markdown="1">
<summary>For experts: fingerprints, brands and origins</summary>

- **Picture or sound?** ✅ A 2026 study found that Samsung and Sony (Samba TV) depend on the picture, LG and VIDAA, Hisense's own system, on the sound. The VIDAA set tested was a Supersonic. LG's traffic fell by 97.3 % when the content had no sound ([Watching the Watchers](https://watchingthewatchers.github.io/watchingthewatchers/)). Roku says it samples pixels ([support page](https://support.roku.com/article/115005739288)).
- **How often?** ✅ In 2024 LG sent data every 15 seconds and Samsung every minute. Their documents speak of a sample every 10 ms and every 500 ms ([IMC 2024](https://arxiv.org/abs/2409.06203)).
- **What is in the message?** ✅ On one Hisense TV sold in the UK: 72 bits about every 0.26 seconds, sent every 2.7 seconds with the device ID, the app name, the input and the time ([analysis](https://github.com/gwerneckp/vidaa-tv-spyware); one TV, not peer-reviewed).
- ⚠️ **Perceptual hashing**, a picture shrunk to 32 × 32 points and 64 bits, is a teaching example of one possible method ([video 03:43](https://youtu.be/t_GK06_3UY8?t=223); [pHash](https://www.phash.org/docs/design.html)). Makers do not publish theirs. The Shazam method is public: [Wang, 2003](https://www.ee.columbia.edu/~dpwe/papers/Wang03-shazam.pdf).
- 🎬 One video measured about 1 KB per minute. ⚠️ That is not a general figure: the LG TV of the 2024 study exchanged about 79 KB per minute with the antenna.
- **Origins:** Zeev Neumeier founded Cognitive Networks, later Inscape, bought by Vizio ([TVREV](https://www.tvrev.com/news/zeev-neumeier-inscape-vizio-tv-analytics-interview)). LG uses the servers of Alphonso ([IMC 2024](https://arxiv.org/abs/2409.06203)), Sony offers Samba TV. 🎬 Gracenote is named as a reference library ([video 08:03](https://youtu.be/t_GK06_3UY8?t=483)).

</details>

## What the measurements show

✅ In 2024 researchers from UCL, UC Davis and Universidad Carlos III recorded the traffic of one Samsung and one LG, in the UK and in California ([Anselmi et al., ACM IMC 2024](https://arxiv.org/abs/2409.06203)).

![Kilobytes per hour exchanged with ACR servers. In the UK the LG TV reached 4,760 with the antenna and 4,297 over HDMI, against about 265 elsewhere. The Samsung reached 750 and 387. In the US free channels were tracked too, with 4,948 on the LG](../assets/charts/acr-traffic.svg)

Source: tables 2 and 4 of the study, logged in, with tracking accepted. For Samsung we added up its ACR servers. Data in both directions; fewer kilobytes do not mean less detail.

- **Antenna and HDMI** gave the most traffic in both countries.
- **The maker's free channels** (Samsung TV Plus, LG Channels) were tracked in the US, not in the UK.
- **Netflix, YouTube, screen casting and the home screen:** much less traffic. The authors conclude that no fingerprints are sent there. ⚠️ That is their inference, because the data is encrypted, and small regular contacts went on.
- **Signing in or out** made no real difference.

### Does turning it off work?

It depends on the brand. In the 2024 study, opting out stopped all contact with the ACR servers. A larger study then tested 12 TVs sold in the US, with 30 runs for each case ([Watching the Watchers](https://watchingthewatchers.github.io/watchingthewatchers/), Northeastern University, to appear at PoPETs 2027).

| System | After opting out |
|---|---|
| LG, Sony (Google TV), Fire TV, VIDAA (used by Hisense; the TV tested was a Supersonic) | ✅ Tracking traffic stopped |
| **Samsung** | ⚠️ Still there in 41 of 60 antenna runs, 18 of 30 HDMI runs and 30 of 30 runs of its own free channels |
| **Vizio** | ⚠️ No visible change |
| **Roku** | ⚠️ The switch does not cover Roku's own streaming service |

**How to read it:** the traffic is encrypted, so it is "consistent with" tracking, not proof of it. ⚠️ Samsung and Vizio dispute that reading, according to [press reports](https://anoni.net/news/en/2026/11/tv-acr/). The TVs were sold in the US; ❓ nobody has yet repeated the test on European models.

**One more trap.** On a Hisense TV sold in the UK, turning off *Personalised Ads* did not stop the fingerprints. Withdrawing consent to the *Enhanced Viewing Service* did, within a second ([analysis](https://github.com/gwerneckp/vidaa-tv-spyware); also reported by [Malwarebytes](https://malwarebytes.com/blog/privacy/2026/12/check-this-setting-to-stop-your-hisense-tv-from-sharing-viewing-data)).

<details markdown="1">
<summary>For experts: limits, servers and other findings</summary>

- **2024 study:** two TVs, one-hour recordings. ACR servers were recognized by the letters "acr" in their names. The UK TVs contacted servers in Amsterdam and London, and one Samsung log server in New York.
- **2026 study:** 12 TVs, 10 makers, 8 systems, 5,943 experiments. No ACR was found on the tested Xumo, Hisense Google TV and TCL Google TV sets, nor on one older Sony. That says nothing about other models or years.
- **What was tracked in 2026:** the antenna on all seven systems with ACR; HDMI on Samsung, LG, Sony, Fire TV and VIDAA; Netflix and YouTube on none. Tubi, a free service with ads, was tracked on Samsung, Sony and VIDAA: an app is not always out of reach.
- **VIDAA** sent its data without encryption. An open server exposed 57 million results from more than a million TVs in about three hours. The server now asks for a login, but the messages are still not encrypted.
- **Vizio's** free channels revealed program titles to an outside company in the clear, with or without the opt-out.
- **Names:** five of the eight systems do not call the switch "content recognition".

</details>

## The other ways a TV tracks you

### Apps

Each app has its own policy and its own trackers. The ACR switch does not touch them. ✅ In 2019 Princeton researchers visited more than 2,000 apps: 69 % of those on Roku and 89 % of those on Fire TV contacted known trackers ([Mohajeri Moghaddam et al., ACM CCS 2019](https://mlab.engineering.nyu.edu/static/ccs-19.pdf); abstract read). The figures are old, the mechanism is not.

### HbbTV, the red button

**HbbTV** lets European channels open web pages on your TV: catch-up, news, games. As on the web, those pages can carry trackers.

✅ A study of 36 channels in five countries found that all of them contacted at least one tracker, 26 before asking for consent ([Tagliaro et al., NDSS 2023](https://www.ndss-symposium.org/wp-content/uploads/2023/02/ndss2023_f102_paper.pdf)). **In Italy, 15 of the 20 channels tested did so before consent, and 6 showed no privacy policy.** The data dates from 2021–2022.

✅ A later study of over 350 channels, mostly in German, found that consent notices push viewers towards "accept" ([Böttger et al., IEEE/IFIP DSN 2025](https://norbert-pohlmann.com/wp-content/uploads/2025/09/480-Privacy-from-5-PM-to-6-AM-Tracking-and-Transparency-Mechanisms-in-the-HbbTV-Ecosystem-Prof-Norbert-Pohlmann.pdf)). HbbTV needs the internet: offline, it cannot send anything.

### Advertising ID

A number that identifies your TV to advertisers, so that apps can recognize it. You can reset or delete it. On Google TV: Settings → Privacy → Ads → Delete advertising ID ([Google](https://support.google.com/googletv/answer/13392198?hl=en)). You still see ads, but not based on that ID.

### Voice and home network

- **Voice:** it needs a consent of its own on LG, and LG says it is off by default ([statement](https://www.lg.com/global/newsroom/news/statements/statement-understanding-privacy-on-lg-smart-tvs/)). ⚠️ In September 2026 Gamers Nexus reported voice transcripts and scans of the home network on LG TVs ([video](https://www.youtube.com/watch?v=6IFVTcM28KA)). LG denies recording in standby, and says that finding other devices is a normal function. We have not checked the test conditions.
- **Network:** a TV can list the devices around it. That is the reason for the guest network.

## Who uses the data, and why

Viewing data serves to aim ads at your household, to measure whether an ad worked, and to sell audience figures.

- **Roku earns from ads and services, not from devices.** ✅ Its devices lose money and its platform makes the profit ([2025 annual report](https://image.roku.com/bWFya2V0aW5n/Roku-2025-Form10-K.pdf); [video 20:02](https://youtu.be/t_GK06_3UY8?t=1202)).
- **Samsung sells it in Europe too.** In 2020 its ad division claimed over 30 million "ads-enabled" TVs in seven European countries, Italy included, and Russia, and described ACR on households that agreed ([Samsung Ads Europe](https://images.samsung.com/is/content/samsung/assets/be/p6_gro2/p6_initial_info/pdf/Samsung_Ads_Consumer_QA_EU-FINAL_3.25.20.pdf)).
- **Turning it off does not erase the past.** Roku says it keeps what it collected while the function was on ([support page](https://support.roku.com/article/115005739288)).
- ⚠️ The margins sometimes quoted for LG's ad business are a video's estimate, not published data ([video 21:41](https://youtu.be/t_GK06_3UY8?t=1301)).
- **Fox is buying Roku.** The deal, about $22 billion, was announced on 15 June 2026 ([Fox Business](https://foxbusiness.com/markets/fox-corporation-announces-22b-acquisition-roku-landmark-streaming-live-tv-deal), owned by the buyer). ⚠️ It is not completed: shareholders approved it in October 2026, the US Department of Justice is still examining it, and closing is expected in the first half of 2027 ([TheWrap](https://www.thewrap.com/industry-news/deals-ma/fox-roku-acquisition-shareholders-approved/)).

## Your rights in Europe

**This section is general information, not legal advice.**

### The short version

- **Tracking needs your consent first.** Silence or a box already ticked does not count.
- **You can say no and change your mind.** Withdrawing must be as easy as accepting.
- **You can ask for your data**, and ask to have it deleted. The company has one month to answer; in complex cases it can take two more.
- **You can complain** to your national authority. In Italy that is the [Garante](https://www.garanteprivacy.it/).

**How to ask:** write to the privacy contact in the TV's privacy policy. Ask for a copy of the viewing data linked to your TV, who received it, and its deletion. Give the serial number and the advertising ID, if you can find them.

### What the law says

| Rule | What it says | In force |
|---|---|---|
| [ePrivacy Directive, article 5(3)](https://eur-lex.europa.eu/eli/dir/2009/136/oj) | Reading or storing information on your device needs informed consent, unless it is strictly necessary for a service you asked for | Yes, through national laws. In Italy: article 122 of the Privacy Code |
| [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | Consent must be free, specific, informed and given by a clear action (articles 4 and 7). Rights to access, erasure and complaint (articles 15, 17 and 77) | Yes |
| [Data Act](https://eur-lex.europa.eu/eli/reg/2023/2854/oj) | You can get the data your connected products generate | Since 12 September 2025 |

⚠️ **The Data Act probably does not cover what you watch.** The Commission uses a connected TV as an example: data on screen brightness is in, the film is out ([explainer](https://digital-strategy.ec.europa.eu/en/factpages/data-act-explained)). Recital 16 also leaves out data generated while playing content. For your viewing history, use the GDPR.

### What is interpretation

**Does the consent rule cover ACR?** Very probably, but no European document we found says so by name.

- ✅ The European data protection authorities list **connected TVs** among the devices the rule protects. They add that data produced on a device and then sent out counts as "gaining access" ([EDPB Guidelines 2/2023](https://www.edpb.europa.eu/system/files/2024-10/edpb_guidelines_202302_technical_scope_art_53_eprivacydirective_v2_en_0.pdf), points 17, 52 and 53).
- ACR does exactly that. The step from those points to ACR is **our inference**.
- Guidelines explain the law as the authorities read it. Courts have the last word.

### What the authorities have done

| Country | Decision | What it means for a TV |
|---|---|---|
| Netherlands, 2013 | The authority found that Philips TVs (TP Vision) recorded viewing, apps and websites with poor information and no valid consent ([report, in Dutch](https://autoriteitpersoonsgegevens.nl/sites/default/files/downloads/pb/pb_20130822-persoonsgegevens-smart-tv.pdf)) | The authority called viewing data sensitive: it paints a detailed picture of a person |
| Italy, 2015 | The Garante examined a Mediaset service on a connected decoder ([decision](https://www.garanteprivacy.it/home/docweb/-/docweb-display/docweb/4015426), in Italian) | Viewing data linked to a device is personal data, **even when the ID is scrambled**. Consent must come first |
| France, 2019 | The CNIL published [advice on connected TVs](https://cnil.fr/fr/televiseurs-connectes-les-conseils-de-la-cnil) (in French) | You must be told the purposes and the partners, and be able to refuse |
| Germany, 2020 | The competition authority examined about 20 makers ([press release](https://www.bundeskartellamt.de/SharedDocs/Meldung/EN/Pressemitteilungen/2020/01_07_2020_SU_Smart-TVs.html)) | Almost all privacy policies had serious faults and broke the GDPR. An inquiry, not a fine |
| Italy, 2021 | [Garante guidelines on cookies and trackers](https://www.garanteprivacy.it/home/docweb/-/docweb-display/docweb/9677876) (in Italian) | They also cover connected objects and "passive" fingerprinting |

❓ We found **no European or Italian decision on ACR itself**, up to 30 December 2026. In Portugal a consumer group has taken LG to court; the case is open ([teltarif](https://www.teltarif.de/en/lg-klage-verbraucherschutz-lauschangriff/news/107393.html)).

### Is ACR active on European TVs?

- **UK:** yes, measured on LG and Samsung in 2024 and on a Hisense in 2026.
- **EU:** ❓ we found no independent measurement on a TV sold in Italy or elsewhere in the EU. LG says that ACR is off by default and not available in every market, without listing them ([statement](https://www.lg.com/global/newsroom/news/statements/statement-understanding-privacy-on-lg-smart-tvs/)).
- **Philips:** its privacy notice for Android TVs says that ACR is off by default and run by an outside company, Inscape ([TP Vision, in Italian](https://www.tpvision.com/pdf/androidtv/Privacy%20e%20Smart%20TV%20%28Italian%29.pdf), April 2018). ❓ We do not know whether this is still true.

So check the menus even if you live in the EU. If the switch is there, turn it off.

<details markdown="1">
<summary>For experts: details and what may change</summary>

- **Terms used by the law:** "terminal equipment" means any device connected to a public network. The rule protects *information*, personal or not. The GDPR applies on top when the data can be linked to a person; recital 30 names device identifiers and IP addresses.
- **Garante 2015 (no. 241):** hashing the network ID does not make the data anonymous, because the same TV can still be singled out. The decision asked for easy withdrawal in the menu, separate consent for marketing, and storage for 12 months, plus 3.
- **Netherlands:** the report covers the law of the time, before the GDPR. The company changed its policy during the inquiry. The authority still says that a pre-ticked box is not consent ([page on smart TVs](https://www.autoriteitpersoonsgegevens.nl/en/themes/internet-and-smart-devices/internet-of-things/smart-tv)).
- **Digital Omnibus:** in November 2025 the Commission proposed changes to these rules. In October 2026 the Council agreed its position, with new cases that need no consent. Parliament has not finished, so **nothing has changed yet** ([European Parliament](https://www.europarl.europa.eu/legislative-train/theme-a-new-plan-for-europe-s-sustainable-prosperity-and-competitiveness/file-digital-package), checked 2026-12-30).

</details>

## What happened in the United States

The US has no general federal privacy law like the GDPR. Cases rest on rules against deceiving consumers.

| When | What happened |
|---|---|
| 2015 | ProPublica reveals that Vizio TVs track viewing [by default](https://www.propublica.org/article/own-a-vizio-smart-tv-its-watching-you) |
| February 2017 | ✅ Vizio pays **$2.2 million** to settle charges by the FTC and New Jersey. According to the charges, it collected second-by-second viewing data from about 11 million TVs and sold it with details such as age and income. It must now ask for express consent ([FTC](https://www.ftc.gov/news-events/news/press-releases/2017/02/vizio-pay-22-million-ftc-state-new-jersey-settle-charges-it-collected-viewing-histories-11-million)) |
| 15 December 2025 | Texas sues Samsung, LG, Sony, Hisense and TCL over ACR ([Texas AG](https://www.texasattorneygeneral.gov/news/releases/attorney-general-paxton-sues-five-major-tv-companies-including-some-ties-ccp-spying-texans)) |
| December 2025 | A judge temporarily stops Hisense ([Willkie](https://complianceconcourse.willkie.com/articles/texas-ag-obtains-tro-to-prevent-hisense-from-collecting-consumers-viewing-information-through-its-smart-tvs/)). The same request against LG and TCL is refused ([Bloomberg](https://news.bgov.com/privacy-and-data-security/lg-tcl-get-early-wins-in-paxtons-illegal-tv-spying-litigation)) |
| January 2026 | A similar order against Samsung is cancelled the next day ([Fox 4](https://www.fox4news.com/news/texas-court-vacates-restraining-order-against-samsung)) |
| February 2026 | Samsung settles: express consent before collecting ACR data in Texas ([Texas AG](https://www.texasattorneygeneral.gov/news/releases/attorney-general-paxton-secures-major-agreement-samsung-ensure-texans-are-protected-smart-tvs)) |
| May 2026 | LG settles: a clear pop-up, consent and a way out ([Fox 7](https://www.fox7austin.com/news/lg-smart-tv-acr-data-collection-texas-settlement), [Texas AG](https://www.texasattorneygeneral.gov/news/releases/attorney-general-ken-paxton-secures-major-agreement-lg-protect-texans-privacy-and-stop-data-being)) |

**Still open:**

- **Sony and Hisense:** we found no settlement up to 30 December 2026.
- **TCL:** ⚠️ a video says that TCL left the case because Texas had no jurisdiction over it ([video 17:16](https://youtu.be/t_GK06_3UY8?t=1036)). A [case tracker](https://settlementinsight.com/tcl-tv-lawsuit) that cites Bloomberg Law supports this for TCL's North American company, after a hearing on 27 March 2026. ❓ We have not seen the court's decision.
- The Texas AG site blocks automatic reading, so we read its releases only as search excerpts.

<details markdown="1">
<summary>For experts: LG's arbitration clause</summary>

✅ In the US, LG's warranty sends disputes about the product to binding arbitration and rules out class actions. Buyers can opt out within 30 days of purchase ([LG USA](https://www.lg.com/us/arbitration)).

⚠️ Press reports speak of a similar clause in the terms of use of the TV itself ([Decrypt](https://decrypt.co/377637/lg-tv-might-be-listening-even-when-off)). A search excerpt from LG's help pages confirms that the arbitration part of those terms changed on 28 August 2026. ❓ We could not open the text. This concerns US buyers.

</details>

## Common claims, checked

| Claim | Verdict |
|---|---|
| "With an external box the TV can't see what I watch" | ❌ Only if the TV is offline. On most brands ACR also works over HDMI |
| "The TV sends screenshots to the maker" | ⚠️ Studies point to fingerprints, not pictures. Your viewing history is still the result |
| "Turning off personalized ads stops the tracking" | ❌ They are separate switches. On a tested Hisense the fingerprints went on |
| "Once ACR is off, it's off" | ⚠️ True on four systems of the 2026 study. Not on Samsung, Vizio or Roku |
| "In Europe the GDPR blocks all this" | ⚠️ It requires consent, it does not block. HbbTV channels were found tracking before asking |
| "A guest network stops the tracking" | ❌ It hides your other devices. The TV still reaches the internet |
