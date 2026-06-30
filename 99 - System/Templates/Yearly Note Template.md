---
up:
  - "[[03 - Resources/Sources/CALENDAR.base#Weekly]]"
related:
created: <% tp.date.now('YYYY-MM-DD HH:mm') %>
tags:
  - journal/yearly
aliases:
enjoyment:
---
# 

### [[04 - Calendar/Yearly/<% tp.date.now('YYYY', "P-1Y", tp.file.title, "YYYY") %>|Last Year]] | [[04 - Calendar/Yearly/<% tp.date.now('YYYY', "P1Y", tp.file.title, "YYYY") %>|Next Year]]

## Months

<%*
for (let i = 0; i < 12; i++) {
    let month = moment(tp.file.title, "YYYY").startOf("year").add(i, "months");
    let yearFolder = month.format("YYYY");
    let fileTitle = month.format("YYYY-MM");
    let monthName = month.format("MMMM");
    tR += `- [[04 - Calendar/Monthly/${yearFolder}/${fileTitle}|${monthName}]]\n`;
}
-%>

## Weeks
![[Calendar.base#Weeks this year]]

## Days
![[Calendar.base#Days this year]]

## Notes this year
![[Calendar.base#Notes this year]]