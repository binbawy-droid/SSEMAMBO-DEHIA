// Paste into Extensions > Apps Script inside your
// "BINBAWY TECH UG — Sales Pipeline & Revenue Tracker" Google Sheet,
// then Deploy > New deployment > Web app (Anyone can access).

function doPost(e) {
  try {
    var data = JSON.parse(e.postData.contents);
    var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Sheet1');
    sheet.appendRow([
      data.businessName || '',
      data.area || 'Kampala / Remote',
      data.category || 'Inbound Web Order',
      data.contact || '',
      data.notes || '',
      'Binbawy Tech Web App',
      data.contact || '',
      data.offerName || '',
      Number(data.value || 0),
      'New Order',
      new Date().toISOString().slice(0, 10),
      '',
      'Payment: ' + (data.payment || 'TBD'),
      0,
      0
    ]);

    MailApp.sendEmail({
      to: 'binbawy@gmail.com',
      subject: 'New Binbawy Tech Order: ' + (data.businessName || 'Client'),
      body: 'Client: ' + (data.clientName || '') + '\nBusiness: ' + (data.businessName || '') +
            '\nPackage: ' + (data.offerName || '') + ' ($' + (data.value || 0) + ')' +
            '\nContact: ' + (data.contact || '') + '\nPayment: ' + (data.payment || '') +
            '\nNotes: ' + (data.notes || '')
    });

    return ContentService.createTextOutput(JSON.stringify({ status: 'ok' }))
      .setMimeType(ContentService.MimeType.JSON);
  } catch (err) {
    return ContentService.createTextOutput(JSON.stringify({ status: 'error', message: err.toString() }))
      .setMimeType(ContentService.MimeType.JSON);
  }
}
