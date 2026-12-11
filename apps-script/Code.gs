/**
 * RIA Collective: saves website applications, referrals and (until beehiiv is set up) newsletter
 * signups into this Google Sheet, emails you on each submission, and sends a weekly reminder
 * listing everyone still marked "New".
 *
 * Setup (once): paste this file into Extensions > Apps Script, run setup(), then
 * Deploy > New deployment > Web app (Execute as: Me, Who has access: Anyone). Copy the /exec URL.
 */

// Where notifications go. Leave empty to use the Google account that owns the script.
var NOTIFY_EMAIL = '';
// Weekly reminder: day and hour (24h clock, in the script's time zone).
var REMINDER_DAY = ScriptApp.WeekDay.MONDAY;
var REMINDER_HOUR = 9;

var LEADS = 'Leads';
var SUBS = 'Subscribers';
var STATUSES = ['New', 'Contacted', 'Interviewed', 'Client'];
var LEAD_HEADERS = ['Submitted', 'Type', 'Status', 'Name', 'Role', 'Property', 'Rooms', 'Phone', 'Email',
  'City and state', 'Instagram', 'Topics', 'Notes', 'Referred by', 'Status updated'];
var SUB_HEADERS = ['Submitted', 'Name', 'Email', 'Page'];

function notifyEmail_() {
  return NOTIFY_EMAIL || Session.getEffectiveUser().getEmail();
}

/** Run once from the editor. Creates the tabs, the Status dropdown and the weekly reminder. */
function setup() {
  var ss = SpreadsheetApp.getActive();
  var leads = ss.getSheetByName(LEADS) || ss.insertSheet(LEADS);
  if (leads.getLastRow() === 0) leads.appendRow(LEAD_HEADERS);
  leads.setFrozenRows(1);
  leads.getRange(1, 1, 1, LEAD_HEADERS.length).setFontWeight('bold').setBackground('#ffb800');

  var statusCol = leads.getRange(2, 3, leads.getMaxRows() - 1, 1);
  statusCol.setDataValidation(SpreadsheetApp.newDataValidation()
    .requireValueInList(STATUSES, true).setAllowInvalid(false).build());

  var colors = {New: '#ffe0c2', Contacted: '#fff2b3', Interviewed: '#d9ecff', Client: '#c9f2d0'};
  var rules = STATUSES.map(function (s) {
    return SpreadsheetApp.newConditionalFormatRule().whenTextEqualTo(s).setBackground(colors[s])
      .setRanges([statusCol]).build();
  });
  leads.setConditionalFormatRules(rules);

  var subs = ss.getSheetByName(SUBS) || ss.insertSheet(SUBS);
  if (subs.getLastRow() === 0) subs.appendRow(SUB_HEADERS);
  subs.setFrozenRows(1);
  subs.getRange(1, 1, 1, SUB_HEADERS.length).setFontWeight('bold').setBackground('#ffb800');

  var blank = ss.getSheetByName('Sheet1');
  if (blank && blank.getLastRow() === 0 && ss.getSheets().length > 2) ss.deleteSheet(blank);

  ScriptApp.getProjectTriggers().forEach(function (t) {
    if (['weeklyReminder', 'onStatusEdit'].indexOf(t.getHandlerFunction()) >= 0) ScriptApp.deleteTrigger(t);
  });
  ScriptApp.newTrigger('weeklyReminder').timeBased().onWeekDay(REMINDER_DAY).atHour(REMINDER_HOUR).create();
  ScriptApp.newTrigger('onStatusEdit').forSpreadsheet(ss).onEdit().create();
}

/** Receives form posts from the website. */
function doPost(e) {
  var lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    var p = (e && e.parameter) || {};
    var clean = function (k) { return String(p[k] || '').trim().slice(0, 2000).replace(/^[=+\-@]/, "'$&"); };
    var ss = SpreadsheetApp.getActive();
    var now = new Date();
    var type = clean('type');

    if (type === 'Subscriber') {
      ss.getSheetByName(SUBS).appendRow([now, clean('name'), clean('email'), clean('page')]);
      return ok_();
    }

    var leads = ss.getSheetByName(LEADS);
    var added = [];
    if (type === 'Application') {
      leads.appendRow([now, 'Application', 'New', clean('name'), clean('role'), clean('property'), clean('rooms'),
        clean('phone'), clean('email'), clean('location'), clean('instagram'), clean('topics'), clean('notes'), '', '']);
      added.push(['Application', clean('name') + ' (' + clean('property') + ')',
        'Phone: ' + clean('phone') + '\nEmail: ' + clean('email') + '\nRole: ' + clean('role') + '\nRooms: ' + clean('rooms') +
        '\nCity: ' + clean('location') + '\nInstagram: ' + clean('instagram') + '\nTopics: ' + clean('topics') +
        '\nNotes: ' + clean('notes')]);
      if (clean('ref_name')) {
        leads.appendRow([now, 'Referral', 'New', clean('ref_name'), '', '', '', clean('ref_phone'), clean('ref_email'),
          '', '', '', '', clean('name') + ' (' + clean('property') + ')', '']);
        added.push(['Referral', clean('ref_name'),
          'Phone: ' + clean('ref_phone') + '\nEmail: ' + clean('ref_email') + '\nReferred by: ' + clean('name')]);
      }
    } else if (type === 'Referral') {
      var by = clean('referrer_name') + [clean('referrer_email'), clean('referrer_phone')].filter(String).map(function (x) { return ', ' + x; }).join('');
      leads.appendRow([now, 'Referral', 'New', clean('name'), '', clean('property'), '', clean('phone'), clean('email'),
        clean('location'), clean('instagram'), '', clean('notes'), by, '']);
      added.push(['Referral', clean('name') + (clean('property') ? ' (' + clean('property') + ')' : ''),
        'Phone: ' + clean('phone') + '\nEmail: ' + clean('email') + '\nCity: ' + clean('location') +
        '\nInstagram: ' + clean('instagram') + '\nWhy: ' + clean('notes') + '\nReferred by: ' + by]);
    } else {
      return ok_();
    }

    var body = added.map(function (a) { return a[0] + ': ' + a[1] + '\n' + a[2]; }).join('\n\n') +
      '\n\nOpen the sheet: ' + ss.getUrl();
    MailApp.sendEmail(notifyEmail_(), 'RIA Collective: new ' + added.map(function (a) { return a[0].toLowerCase(); }).join(' + ') +
      ' from ' + added[0][1], body);
    return ok_();
  } finally {
    lock.releaseLock();
  }
}

function doGet() {
  return ContentService.createTextOutput('RIA Collective form endpoint is running.');
}

function ok_() {
  return ContentService.createTextOutput(JSON.stringify({ok: true})).setMimeType(ContentService.MimeType.JSON);
}

/** Stamps the date when you change someone's Status. */
function onStatusEdit(e) {
  var sh = e.range.getSheet();
  if (sh.getName() !== LEADS || e.range.getColumn() !== 3 || e.range.getRow() < 2) return;
  sh.getRange(e.range.getRow(), 15, e.range.getNumRows(), 1).setValue(new Date());
}

/** Weekly email listing everyone still marked "New". */
function weeklyReminder() {
  var ss = SpreadsheetApp.getActive();
  var rows = ss.getSheetByName(LEADS).getDataRange().getValues().slice(1);
  var tz = ss.getSpreadsheetTimeZone();
  var waiting = rows.filter(function (r) { return r[2] === 'New'; });
  if (!waiting.length) return;
  var lines = waiting.map(function (r) {
    var days = Math.floor((new Date() - new Date(r[0])) / 864e5);
    return '- ' + r[1] + ': ' + r[3] + (r[5] ? ' (' + r[5] + ')' : '') + ', ' + [r[7], r[8]].filter(String).join(', ') +
      ', waiting ' + days + ' day' + (days === 1 ? '' : 's') + ' since ' + Utilities.formatDate(new Date(r[0]), tz, 'MMM d');
  });
  MailApp.sendEmail(notifyEmail_(), 'RIA Collective: ' + waiting.length + ' ' + (waiting.length === 1 ? 'person' : 'people') + ' not followed up yet',
    'These are still marked New. Change their Status once you reach out.\n\n' + lines.join('\n') + '\n\nOpen the sheet: ' + ss.getUrl());
}
