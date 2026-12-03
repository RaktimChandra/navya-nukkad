/**
 * Navya Nukkad field research: builds two Google Forms and one response spreadsheet.
 *
 *   1. "Cooking gas survey"  - for people who cook at home (renters, students, migrant workers, families)
 *   2. "Outlet visit tally"  - one entry per HP outlet or HP Gas showroom the team visits
 *
 * How to run (about 3 minutes):
 *   - Open https://script.google.com and click "New project".
 *   - Delete what is in the editor, paste this whole file, click Save.
 *   - Choose the function "createAll" in the toolbar and click Run.
 *   - Allow the permissions Google asks for (it needs to create Forms and a Sheet in your Drive).
 *   - Open "Execution log": it prints the two links to share and the response sheet link.
 *
 * Both forms write into ONE spreadsheet ("Navya Nukkad field data"), one tab per form.
 * No names, phone numbers or emails are collected.
 */

function createAll() {
  var ss = SpreadsheetApp.create('Navya Nukkad field data');
  var survey = buildSurvey_();
  var tally = buildTally_();
  [survey, tally].forEach(function (f) {
    f.setDestination(FormApp.DestinationType.SPREADSHEET, ss.getId());
    try { f.setPublished(true); } catch (e) { /* older Forms: already published */ }
    f.setAcceptingResponses(true);
  });
  Logger.log('SURVEY link (share on WhatsApp):  ' + survey.getPublishedUrl());
  Logger.log('OUTLET TALLY link (team only):    ' + tally.getPublishedUrl());
  Logger.log('Responses sheet:                  ' + ss.getUrl());
  Logger.log('Edit survey:                      ' + survey.getEditUrl());
  Logger.log('Edit tally:                       ' + tally.getEditUrl());
}

function mc_(form, title, choices, help, required) {
  var it = form.addMultipleChoiceItem().setTitle(title).setChoiceValues(choices);
  if (help) it.setHelpText(help);
  it.setRequired(required !== false);
  return it;
}

function cb_(form, title, choices, help, required) {
  var it = form.addCheckboxItem().setTitle(title).setChoiceValues(choices);
  if (help) it.setHelpText(help);
  it.setRequired(required !== false);
  return it;
}

function buildSurvey_() {
  var f = FormApp.create('Cooking gas: 2-minute survey');
  f.setDescription(
    'Students of SRM Institute of Science and Technology are studying how people in Chennai get cooking gas, ' +
    'for a college competition run by HPCL. 12 questions, about 2 minutes. ' +
    'We do not ask your name, phone number or address. Thank you!\n\n' +
    'Tamil/Hindi speakers: a team member can read the questions out to you.');
  f.setCollectEmail(false);
  f.setLimitOneResponsePerUser(false);
  f.setShowLinkToRespondAgain(false);
  f.setProgressBar(true);
  f.setConfirmationMessage('Thank you. Your answers help us design a faster way to refill cooking gas.');

  f.addSectionHeaderItem().setTitle('About you');
  mc_(f, '1. Where do you live?', ['OMR (Thoraipakkam to Kelambakkam)', 'GST Road (Tambaram to Maraimalai Nagar)', 'Elsewhere in Chennai', 'Outside Chennai']);
  mc_(f, '2. Who do you live with?', ['Alone', 'With friends or roommates', 'Family of 2 to 3', 'Family of 4 or more']);
  mc_(f, '3. Your home is', ['Rented house or flat', 'PG or hostel', 'Own house or flat', 'Staff quarters or work site']);
  mc_(f, '4. You are mainly a', ['Student', 'IT or office employee', 'Construction, factory or delivery worker', 'Shop or small business owner', 'Homemaker', 'Other']);

  f.addPageBreakItem().setTitle('How you cook today');
  cb_(f, '5. What do you cook with? (tick all)', ['14.2 kg LPG cylinder (normal home connection)', '5 kg small LPG cylinder', '10 kg composite cylinder (HP Navya / Indane XtraLite)', 'Piped gas (PNG)', 'Induction or electric', 'Kerosene, wood or other', 'I do not cook at home']);
  mc_(f, '6. How often do you need a new (full) LPG cylinder?', ['Within 1 month', 'Every 1 to 2 months', 'Every 2 to 3 months', 'Every 3 months or longer', 'Do not know', 'I do not use LPG']);
  mc_(f, '7. How do you usually get a full cylinder?', ['Book online or by phone, delivered home', 'Carry the empty to the gas agency or showroom myself', 'Buy at a petrol pump or shop', 'House owner, PG or employer arranges it', 'From someone who is not an official gas agency', 'I do not use LPG']);
  mc_(f, '8. The last time your gas ran out, how long were you without gas?', ['A few hours', 'About 1 day', '2 to 3 days', 'More than 3 days', 'It has never run out', 'I do not use LPG']);

  f.addPageBreakItem().setTitle('A new idea');
  f.addSectionHeaderItem().setTitle('Imagine this')
    .setHelpText('Your phone tells you about 3 days before your gas runs out. A full, sealed 10 kg cylinder is kept for you at an HP petrol pump or HP Gas showroom near you. You hand over your empty and take the full one in about 2 minutes. You pay only for the gas.');
  mc_(f, '9. Would you swap your cylinder this way?', ['Yes, every time', 'Sometimes (when it is on my way)', 'No, I prefer home delivery', 'No, not interested in this cylinder'], 'This is the most important question for us. Please answer honestly.');
  mc_(f, '10. How far would you go to swap?', ['Less than 500 m', 'Up to 1 km', 'Up to 2 km', 'Up to 5 km', 'I would not go']);
  cb_(f, '11. What matters most to you? (pick up to 2)', ['Lowest price', 'Get gas the same day, no waiting', 'No address proof needed', 'Knowing how much gas is left', 'Light cylinder, easy to carry', 'Safety']);
  mc_(f, '12. For home delivery of a cylinder, how much extra would you pay?', ['Nothing', 'Up to Rs 30', 'Rs 30 to 60', 'More than Rs 60']);
  f.addParagraphTextItem().setTitle('Anything else about getting cooking gas? (optional)').setRequired(false);
  return f;
}

function buildTally_() {
  var f = FormApp.create('Navya Nukkad: outlet visit tally (team only)');
  f.setDescription(
    'One entry per outlet visit. Introduce yourself as SRM students on a college project, ask permission before ' +
    'observing or asking questions, do not photograph customers, and do not write down anyone\'s name. ' +
    'Observe the counter for 30 minutes if you can.');
  f.setCollectEmail(false);
  f.setLimitOneResponsePerUser(false);
  f.setProgressBar(true);

  mc_(f, 'Team member', ['Raktim', 'Nipun', 'Pronov']);
  f.addTextItem().setTitle('Outlet name (as on the board)').setRequired(true);
  mc_(f, 'Outlet type', ['HP fuel outlet (petrol pump)', 'HP Gas distributor showroom', 'IOCL / BPCL fuel outlet', 'IOCL / BPCL gas showroom', 'Kirana or other shop selling cylinders']);
  f.addTextItem().setTitle('Area / locality (e.g. Potheri, Navalur)').setRequired(true);
  cb_(f, 'Which small cylinders are on sale here? (tick what you saw or were told)', ['5 kg FTL (HP Appu / Chhotu / Mini)', 'HP Navya 10 kg', 'Indane XtraLite 10 kg', 'None']);
  f.addTextItem().setTitle('Full small cylinders you could see in stock (number)').setRequired(true)
    .setValidation(FormApp.createTextValidation().requireNumber().build());
  f.addTextItem().setTitle('Minutes you observed the counter').setRequired(true)
    .setValidation(FormApp.createTextValidation().requireNumber().build());
  f.addTextItem().setTitle('Cylinder customers you saw in that time (number)').setRequired(true)
    .setValidation(FormApp.createTextValidation().requireNumber().build());
  f.addTextItem().setTitle('Staff estimate: small-cylinder sales or swaps on a normal day (number, blank if unknown)').setRequired(false);
  f.addTextItem().setTitle('Staff estimate: how many in a busy day during the April 2026 shortage (number, blank if unknown)').setRequired(false);
  mc_(f, 'How often is small-cylinder stock refilled here?', ['Daily', '2 to 3 times a week', 'Weekly', 'When it runs out / on request', 'Do not know']);
  mc_(f, 'Can a customer find out if a full cylinder is in stock before coming?', ['Yes, online or app', 'Yes, by phone', 'No', 'Do not know']);
  f.addParagraphTextItem().setTitle('In the staff\'s words: why don\'t more people come in to swap or buy?').setRequired(false);
  f.addParagraphTextItem().setTitle('Gas showrooms only: does a walk-in sale earn the distributor less than a home delivery? What would make walk-in worth it?').setRequired(false);
  f.addParagraphTextItem().setTitle('Anything else you noticed (queue, space, safety, prices on display)').setRequired(false);
  return f;
}
