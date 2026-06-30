---
up:
  - "[[03 - Resources/Sources/CALENDAR.base#Weekly]]"
related:
created: <% tp.date.now('YYYY-MM-DD HH:mm') %>
tags:
  - journal/weekly
aliases:
enjoyment:
---
# <% moment(tp.file.title).startOf('isoWeek').format("MMM DD") %> - <% moment(tp.file.title).endOf('isoWeek').format("MMM DD") %>

### [[04 - Calendar/Weekly/<% tp.date.now("gggg", -7, tp.file.title, "gggg-[W]ww") %>/<% tp.date.now("gggg-[W]ww", -7, tp.file.title, "gggg-[W]ww") %>|Last Week]] | [[04 - Calendar/Weekly/<% tp.date.now("gggg", 7, tp.file.title, "gggg-[W]ww") %>/<% tp.date.now("gggg-[W]ww", 7, tp.file.title, "gggg-[W]ww") %>|Next Week]]

## Weekly Review
![[Calendar.base#Entries this week]]

## Notes this week
![[Calendar.base#Notes this week]]
