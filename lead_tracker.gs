// https://github.com/ram133
// Clifford Ray Hackett | crh2509@icloud.com | 671-IKNOWME
// Free Google Apps Script webhook logger for Google Sheets (zero paid add-ons)

function doPost(e) {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Leads') ||
    SpreadsheetApp.getActiveSpreadsheet().insertSheet('Leads');
  if (sheet.getLastRow() === 0) {
    sheet.appendRow(['Timestamp', 'Name', 'Contact', 'Source', 'Notes']);
  }
  const data = e && e.postData && e.postData.contents ? JSON.parse(e.postData.contents) : {};
  sheet.appendRow([
    new Date().toISOString(),
    data.name || '',
    data.contact || '',
    data.source || 'web',
    data.notes || ''
  ]);
  return ContentService
    .createTextOutput(JSON.stringify({ status: 'ok' }))
    .setMimeType(ContentService.MimeType.JSON);
}
