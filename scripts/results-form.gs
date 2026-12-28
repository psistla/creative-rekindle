/**
 * Makes the results form: four multiple-choice questions and no text box, so nobody can send
 * a name, a story or a health detail by accident. Keep it that way: no text or "Other" fields.
 *
 * Set up once: open https://script.google.com, choose New project, paste this file in,
 * then choose Run. Google asks for permission. The form's link is in the log.
 */
const ABOUT = `Four quick ticks. "It didn't help" is as useful as "it did."

We can't see who you are, and there is nowhere to type. Google runs this form and may keep its own record of visits. For more privacy, open it in a private window without signing in.

Nobody monitors this form for emergencies. If you are in danger, or thinking about ending your life, call your local emergency number, or find a free helpline at https://findahelpline.com.`;

const THANKS = `Thank you. If most of life feels flat, not just this work, please talk with a doctor, a therapist or someone you trust. You can find a free helpline at https://findahelpline.com.`;

const QUESTIONS = [
  ['Which cause did you try?', ['Depleted', 'Fallow', 'Afraid', 'Borrowed', 'Outgrown', 'Taste gap',
    'Crowded out', 'Captured', 'Wrong project', 'Not sure']],
  ['What happened?', ['It helped', 'No change', 'It got worse', 'I never started']],
  ['How long did you try it?', ['I never started', 'A few days', 'About a week', 'Longer']],
  ['What do you make?', ['Writing', 'Music', 'Visual art or design', 'Crafts', 'Food', 'Code', 'Something else']],
];

function setUp() {
  const form = FormApp.create('Creative Rekindle: did it help?')
    .setDescription(ABOUT)
    .setConfirmationMessage(THANKS)
    .setCollectEmail(false)
    .setPublishingSummary(false)
    .setAllowResponseEdits(false);
  for (const [title, choices] of QUESTIONS) {
    form.addMultipleChoiceItem().setTitle(title).setChoiceValues(choices).setRequired(true);
  }
  Logger.log('Open this in a private window to check that it works without signing in: ' + form.getPublishedUrl());
}
