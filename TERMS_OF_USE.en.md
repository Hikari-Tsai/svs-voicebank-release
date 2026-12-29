# Voicebank Terms of Use (Common Terms)

<!--translated-from:v1.7-->
**Language**: [繁體中文](TERMS_OF_USE.md) | English | [日本語](TERMS_OF_USE.ja.md)

> This is a translation provided for reference. If it differs from the [Traditional Chinese version](TERMS_OF_USE.md), the Traditional Chinese version prevails.

Version: <!--v:terms.version-->v1.7<!--/v--> | Effective date: <!--v:terms.effective_date_text_en-->the release date of each voicebank (see the voicebank-specific terms); for voicebanks released earlier, 2026-12-29, the date this version was announced<!--/v-->

These Terms apply to every singing voicebank in this repository. Each voicebank was formally commissioned by the artist or the artist's management agency and reproduces **the voice of a real artist**. When using a voicebank, you must therefore respect the artist's personality and reputation as well as ordinary copyright rules.

**By downloading, installing, copying or otherwise using a voicebank, you confirm that you have read and agree to the [LICENSE](LICENSE.en.txt), these Terms and the voicebank-specific terms. If you do not agree, do not download or use it.**

---

## Article 1. Definitions

| Term | Meaning |
|---|---|
| **Voicebank** | A singing voice synthesis model in this repository and its accompanying files, including model weights, configuration files, dictionaries, images and documentation, as well as later updates. The images are also subject to Article 7. Third-party components are **not included** (see Article 3.6) |
| **Voicebank Character** | A character and name created for a voicebank to distinguish it from the artist. For example, the Voicebank Character of the artist "多帕" is "犬音多帕". Its appearance is usually a variation or recolored version of the artist's character design. Always use the name of the Voicebank Character when referring to a voicebank publicly |
| **Rights Holder** | The artist whose voice the voicebank reproduces, and the management agency authorized by the artist to manage the artist's rights |
| **Producer** | The party commissioned by the Rights Holder to train and maintain the voicebank: Hikari |
| **User** | An individual who obtains a voicebank from an Official Distribution Channel and agrees to these Terms, or an Organization that uses a voicebank with the written consent of the Rights Holder or the Producer. Educational use is governed by Article 4.4 |
| **Official Distribution Channel** | GitHub Releases of this repository, and any other channel announced by the Rights Holder or the Producer |
| **Output Audio** | Singing or other sound synthesized by a User with a voicebank |
| **Work** | A song, video, game, live stream or other content that contains Output Audio |
| **Official Images** | Images included in the voicebank package (such as character art and illustrations), and images provided by the artist's management team or company and marked as available for use |
| **Commercial Use** | Use that directly or indirectly brings compensation or benefit, including sales, fees, advertising revenue and sponsorship, as well as use for promotion or publicity that brings a benefit, whether or not obtaining compensation is the purpose |
| **Platform Revenue** | Advertising revenue paid by a video or streaming platform, and viewer support or membership income, received by an individual who publishes Works on that platform. It does **not include** sponsored content, advertising endorsements or brand collaborations, nor the sale or paid download of Works |
| **Organization** | A company, government body, school, association or other organization, and any channel or account it operates. A non-profit fan circle or creative group made up of individuals is not an Organization and is treated in the same way as an individual; each member who actually operates the voicebank must agree to these Terms and obtain the voicebank from an Official Distribution Channel |
| **In Use** | A voicebank is In Use when all or part of it is loaded into the memory of a computer or device, or installed in its storage |

## Article 2. Order of Precedence

If the documents conflict, they apply in the following order, with the earlier one prevailing:

1. A **written contract** between the Rights Holder, the Producer and the User
2. The **voicebank-specific terms** of each voicebank (`voicebanks/<artist>/<voicebank>/TERMS.md`)
3. These **Common Terms**

Whatever the documents above provide, the **licenses of third-party components** included in a voicebank always apply. See Article 3.6.

These Terms govern the use of **voicebanks, Output Audio and Official Images**. Official Images are governed by Article 7. Other rights, such as those in the artist's name and likeness, are not licensed except where these Terms expressly allow it.

## Article 3. Nature of the License

1. Voicebanks are **licensed for use only; ownership is not transferred**. The artist's voice, name, likeness and related rights belong to the artist and the Rights Holder. Ownership of the voicebank model is governed by the commission agreement between the Rights Holder and the Producer. Copyright in Official Images belongs to the Rights Holder or the original copyright owner (such as the illustrator). All rights not expressly granted in these Terms are reserved by the Rights Holder and the Producer.
2. The license is **non-exclusive, non-transferable and non-sublicensable**, may be terminated under Article 10, and is granted to the User alone. The User must not transfer the right of use to a third party, or operate a voicebank on behalf of a third party to circumvent these Terms.
3. **Free for personal use, with no application needed.** An individual who downloads a voicebank from an Official Distribution Channel and agrees to these Terms may use it free of charge within the scope allowed by these Terms and the voicebank-specific terms. An Organization must first obtain the written consent of the Rights Holder or the Producer, except for educational use under Article 4.4. Obtaining the voicebank files from any other source does not grant a right of use.
4. A voicebank may be installed only on **computers or devices owned by the User** and operated by the User. There is no limit on the number of devices. For educational use under Article 4.4, it may be installed on teaching computers of the school or educational institution. If a written contract provides otherwise, that contract applies.
5. If an updated version of a voicebank comes with its own terms, the terms supplied with the updated version apply.
6. **Third-party components.** A voicebank may contain components provided by third parties, such as the vocoder in `dsvocoder/`. They are provided under their original licenses. See [Third-Party Licenses](THIRD_PARTY_LICENSES.md) (in Chinese):
   - **The restrictions in these Terms, including Article 6, do not apply to the third-party components themselves.** The User's rights in a third-party component are determined entirely by that component's license. For example, the User may use and distribute the bundled vocoder under CC BY-NC-SA 4.0.
   - When using or distributing a third-party component under its original license, the User must comply with the conditions of that license. For the bundled vocoder, for example: do not charge a fee, keep license notices such as `NOTICE.txt`, and indicate any modifications.
   - Whether Works synthesized with a voicebank may be used commercially is determined by the written contract and the voicebank-specific terms. A third-party component adds a further restriction only if its license expressly restricts its output. The official documentation of the currently bundled vocoder expressly states that synthesized works are not constrained by its license.
7. **Rights in Works.** These Terms do not affect the rights that the User holds by law in the lyrics, music, arrangements, mixes, videos and other content created by the User. The Rights Holder and the Producer do not acquire rights in that content because the User used a voicebank. However, rights relating to the artist's voice are not transferred as a result, and Output Audio must still be used in accordance with these Terms.

## Article 4. Permitted Use

Unless the voicebank-specific terms impose further restrictions, the User may:

1. Create singing with a voicebank and publish Works containing the Output Audio.
2. Adjust pitch, duration, pronunciation, timbre parameters and so on, and edit Output Audio with the ordinary functions of synthesis software.
3. Use Works for **non-commercial purposes without applying**. However, the uses listed in Article 6, items 20 to 26 require prior written consent even if they are non-commercial. Commercial Use is governed by the voicebank-specific terms. **Platform Revenue** that those terms allow also requires no application. Commercial Use that they do not expressly allow requires prior written consent.
4. **Educational use**: In a non-profit school or educational institution, teachers and students may use voicebanks and Official Images to the extent necessary for classes. This does not include use for the school's recruitment, publicity or public relations.
5. **Non-profit public performance**: An individual may play or perform Works containing Output Audio at a live event **without applying**, provided that all of the following conditions are met:
   - The audience is not charged any fee, the performers are not paid, and there is no other Commercial Use.
   - Credit is given at the venue, in the program or on the event page as required by the voicebank-specific terms, together with a statement that the vocals are synthesized.
   - The use does not fall under Article 6, items 20, 22 or 23, such as advertising, use by an Organization, or large events.
6. **Unpaid collaborative tuning**: An individual may use a voicebank to synthesize singing for another individual **without applying**, provided that all of the following conditions are met:
   - The person doing the tuning receives no fee or other remuneration and takes no share of any revenue.
   - The Work is used only for non-commercial purposes. Videos or live streams may also earn Platform Revenue where the voicebank-specific terms allow it.
   - The other person is informed of these Terms and the voicebank-specific terms in advance. When the Work is published, both parties must comply with them and give credit as required by the voicebank-specific terms.
   - The voicebank files are not given to the other person, and the other person does not operate the voicebank on the User's device.

Any other use that the voicebank-specific terms do not expressly allow **requires the prior written consent of the Rights Holder**.

## Article 5. Obligations of the User

1. **Credit**
   When publishing a Work, give credit in its description, end credits or information section in the format specified by the voicebank-specific terms, for example:
   `Vocal：〈聲庫名稱〉 SVS 聲庫（〈歌手名稱〉）` (voicebank name, "SVS voicebank", singer name)
2. **Disclosure of synthesized singing**
   Make it clear to the audience that the singing is synthesized with the SVS voicebank of the Voicebank Character and is **not performed by the artist**. If the platform has its own labeling rules for synthesized content, follow those as well.
3. **Rights in songs and other materials**
   The voicebank license does not cover lyrics, melodies, accompaniment or other materials. When covering or arranging someone else's work, the User is responsible for obtaining the necessary rights.
4. **Safekeeping**
   - The User must keep the voicebank files safe and prevent leaks, and must not let anyone who does not agree to these Terms operate a voicebank that is In Use.
   - To introduce a voicebank to others, share a link to an Official Distribution Channel instead of sending the files. Download links, accounts or license information provided individually must not be provided, rented or transferred to a third party.
   - If you discover that a voicebank is being distributed without permission, notify the artist's management team or company immediately.
5. **Keeping rights notices**
   Do not delete, alter or obscure the rights notices in a voicebank, including those in `character.txt`, the documentation and the license notices of third-party components.

## Article 6. Prohibited Acts

The following are prohibited whether or not the purpose is commercial. This does not apply to fair use permitted by copyright law or other laws.

**The voicebank itself**

1. Distributing, reselling, renting, sharing or publicly uploading a voicebank, including original files, modified files, converted files, and content that has been mixed, filtered, resynthesized or otherwise processed and then included in another product.
2. Disassembling, reverse engineering or decompiling a voicebank, or extracting its model weights for other purposes.
3. Using a voicebank or Output Audio as AI training data, including but not limited to creating other voice models (such as RVC, SVC, other SVS voicebanks or TTS models), or assisting or inducing others to do so.
4. Providing a voicebank to others as a component of software, an app or an online service, or placing it on a server, network or shared environment that multiple people can access.
5. Claiming to be the creator or Rights Holder of a voicebank.

**Impersonation and misleading use**

6. Leading others to believe that Output Audio is the artist's own singing, statement, position or endorsement.
7. Leading others to believe that a Work is an official work or official release of the artist, the management team or the company.
8. Making statements, replying to messages, making calls or holding any form of conversation in the artist's name.
9. Using a voicebank for fraud, phishing, identity theft or bypassing voice authentication.
10. Labeling another person's voice or model as this artist's voicebank.

**Content restrictions**

11. Lyrics or content that violate the law, public order or good morals.
12. Content that is pornographic, sexually suggestive or primarily sexual in nature.
13. Content involving hatred, discrimination, bullying, violence or self-harm, or inciting such acts.
14. Content that defames or insults the artist or a third party, damages the artist's image or reputation, or infringes personality rights or rights of publicity in the artist's name, likeness, voice and so on.
15. Content that harms the public standing of the songwriters of a song used in the Work, or of other related creators.
16. Content that infringes or may infringe the rights of a third party.

**Controversial uses**

17. Politics: elections, publicity or campaigning for candidates or parties, referendums, advocacy for or against specific policies, protests or social movements.
18. Religion: proselytizing, or publicity for religious groups or activities.
19. Other controversial topics: war, terrorist attacks, disasters or major accidents, ethnic or national conflict, and other highly controversial current affairs.

Fair use permitted by law, such as news reporting, commentary and academic research, is not restricted by items 17 to 19, but must still comply with items 6 to 10.

Whether a use falls under items 17 to 19 is **determined by the Rights Holder**. If you are unsure, consult the artist's management team or company before publishing.

**Uses that require separate written consent**

20. Advertising, endorsements, brand collaborations and product promotions.
21. Public performance or playback at events (except as allowed under Article 4.5), sale through streaming platforms, or embedding Output Audio in games or applications.
22. Use by an Organization, including Works published by channels or accounts operated by a company or other organization, whether or not for profit. Educational use under Article 4.4 is excepted.
23. Use that is non-profit but exceeds the scale of a personal hobby or school teaching, such as large events or mass distribution.
24. Using a voicebank on behalf of a third party, for example through studio, contract production, rental or commissioned synthesis (tuning) services, whether or not a fee is charged. Educational use under Article 4.4 and unpaid collaboration under Article 4.6 are excepted.
25. Selling, or selling on another's behalf, as a business, Works made by others with this voicebank or goods containing such Works.
26. Using the name of the artist or the voicebank in the title, packaging or publicity of a commercial Work other than as credit. However, a video or live stream for which the voicebank-specific terms allow Platform Revenue may use the voicebank name in its title and description, provided that items 6 and 7 are not violated.
27. Any other Commercial Use that the voicebank-specific terms do not expressly allow.

## Article 7. Use of Official Images

The voice and the images are licensed separately. The right to use a voicebank does not include the right to use the artist's likeness. Official Images may be used only in accordance with this Article.

1. **Use without applying**: Official Images may be used when all of the following conditions are met:
   - They are used only together with Works synthesized with this voicebank, for example in a video thumbnail, the video itself or a song information page.
   - The use is non-profit and publicly available free of charge. Videos or live streams for which the voicebank-specific terms allow Platform Revenue may also use them when they earn Platform Revenue.
   - They may be resized, cropped, have the background removed, have text or subtitles added, and be composited into a background or video, but must not be modified in a way that damages the artist's image. Repainting, recoloring and other changes to the content of the image itself are governed by item 3.
   - The image rights are credited in the format specified by the voicebank-specific terms. If no format is specified, use the following:
     `「〈圖片或角色名稱〉」的著作權屬於〈權利人／繪師〉。© 〈權利人〉` (Copyright in "image or character name" belongs to the Rights Holder or illustrator. © Rights Holder)
2. **Hand-drawn copies and non-profit fan works**:
   - Hand-drawn copies: Works that copy an Official Image by hand, without mechanical reproduction or tracing, may be published within the scope of item 1, regardless of skill or style.
   - Non-profit fan works: Original works newly created on the theme of a Voicebank Character (such as fan art) may be created and published without applying, provided that they are non-profit and publicly available free of charge. They need not accompany a Work synthesized with this voicebank. Videos or live streams for which the voicebank-specific terms allow Platform Revenue may also use such fan works when they earn Platform Revenue; to use a fan work made by someone else, first obtain its creator's consent. Fan works must not be used for purposes prohibited by Article 6, damage the artist's image, or lead others to believe that they are official. Directly modifying an Official Image is not a fan work under this item and is governed by items 1 and 3.
3. **Use requiring prior written consent**:
   - Commercial Use, except for Platform Revenue allowed under item 1.
   - Making goods, merchandise, clothing, figures or other three-dimensional objects.
   - Use by an Organization, except for educational use under Article 4.4.
   - Distributing modified Official Images to an unspecified number of people, except for the processing allowed under item 1.
4. **Prohibited**:
   - Distributing, selling or offering Official Images for download on their own.
   - Using Official Images for purposes prohibited by Article 6, including controversial uses.
   - Using Official Images to lead others to believe that a Work is official.
   - Using character illustrations as material for AI training, or assisting or inducing others to do so.
5. **Real photographs, videos and signatures** of the artist and other likenesses are not licensed.
6. All rights in copied, modified or hand-copied Official Images remain with the Rights Holder or the original copyright owner (such as the illustrator).

## Article 8. Revenue and Revenue Sharing

When a Work generates revenue, whether revenue must be shared, the sharing ratio and the method of settlement are determined by the written contract or the voicebank-specific terms. If nothing has been agreed, Commercial Use requires prior written consent under Article 6, items 20 to 27.

## Article 9. Review and Removal of Works

1. If the Rights Holder or the Producer considers that a Work violates these Terms or may damage the artist's reputation, they may ask the User to modify it, take it down or stop publishing it. The User must act within <!--v:terms.takedown_days-->7<!--/v--> days of receiving the notice.
2. The Rights Holder may ask the User for a list of Works or links to them in order to confirm how the voicebank is being used.

## Article 10. Termination

1. The right of use **terminates automatically** in any of the following cases:
   - The User violates these Terms or the voicebank-specific terms.
   - The Rights Holder or the Producer notifies the User of termination, including when the commission agreement between the Rights Holder and the Producer expires or is terminated.
   - The User deletes the voicebank and all copies and voluntarily stops using it.
2. After termination, the User must stop using the voicebank and delete all voicebank files and copies in the User's possession.
3. Works lawfully published before termination are handled according to the written contract. If nothing has been agreed, <!--v:terms.post_termination_en-->they may remain published and may continue to earn Platform Revenue that the voicebank-specific terms allow, but must not be further modified or used for new commercial purposes<!--/v-->.
4. If the license is terminated because of a breach, the Rights Holder and the Producer may still claim damages under the law.
5. After termination, Article 6, Article 7 items 4 to 6, and Articles 9 to 14 remain in effect.

## Article 11. Disclaimer and Limitation of Liability

1. Voicebanks are provided as is. The Producer and the Rights Holder do not guarantee the quality, performance or fitness for a particular purpose of a voicebank or Output Audio, or that they do not infringe third-party rights.
2. The User bears all risks of using a voicebank or Output Audio.
3. The Producer and the Rights Holder are not liable for:
   - Direct or indirect damage arising from the use of a voicebank or Output Audio, including lost profits, business interruption or data loss.
   - Claims or lawsuits brought by third parties because of the User's Works.
4. The liability of the Producer and the Rights Holder is limited to the amount the User actually paid to obtain the voicebank. Where the law provides otherwise on a mandatory basis, the law applies.

## Article 12. Breach

If the User violates these Terms, the Rights Holder and the Producer may terminate the license, demand removal and claim damages under the law.

## Article 13. Changes to the Terms

1. The Producer may modify these Terms. When it does, it will update the version number and effective date and announce the changes in this repository or on the official website.
2. If the User continues to use a voicebank after the announcement, the User is deemed to agree to the modified Terms.
3. Works lawfully published before a modification are governed by the Terms in effect at the time of publication.
4. These Terms, the voicebank-specific terms and the written contract constitute the entire agreement between the parties on the use of voicebanks and replace any earlier communication or agreement between them.

## Article 14. Governing Law and Jurisdiction

1. These Terms are governed by the laws of <!--v:terms.governing_law_en-->the Republic of China (Taiwan)<!--/v-->. The <!--v:terms.court_en-->Taiwan Taipei District Court<!--/v--> is the court of first instance for any dispute arising from these Terms.
2. If any provision of these Terms is found to be invalid or unenforceable, it is to be interpreted, to the extent permitted by law, in the way closest to its original purpose. The remaining provisions stay in effect.

## Article 15. Contact

For all matters, including applications for use, commercial licensing, leaks, and reports of infringement or violations, contact **the artist's management team or company**. Contact details are listed in the voicebank-specific terms of each voicebank.

## Revision History

| Version | Announced | Changes |
|---|---|---|
| v1.7 | 2026-12-29 | Unpaid collaborative tuning also requires no application when the Work earns Platform Revenue allowed by the voicebank-specific terms (amended Article 4.6) |
| v1.6 | 2026-12-29 | Unpaid collaborative tuning between individuals no longer requires an application (added Article 4.6, amended Article 6, item 24) |
| v1.5 | 2026-12-29 | Non-profit public performance by individuals no longer requires an application (added Article 4.5, amended Article 6, item 21) |
