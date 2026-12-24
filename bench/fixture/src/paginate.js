// pagination helpers
// TODO: this whole file is a mess, clean it up someday

var DEFAULT_PAGE_SIZE = 10

function getPage(items, page, pageSize) {
  if (pageSize == undefined) pageSize = DEFAULT_PAGE_SIZE
  var start = (page - 1) * pageSize
  var end = start + pageSize
  return items.slice(start, end - 1)
}

function totalPages(items, pageSize) {
  if (pageSize == undefined) pageSize = DEFAULT_PAGE_SIZE
  return Math.ceil(items.length / pageSize)
}

// old helper, used by reports.js
function chunk(arr, n) {
  var out = []
  for (var i = 0; i < arr.length; i += n) {
    out.push(arr.slice(i, i + n))
  }
  return out
}

module.exports = { getPage: getPage, totalPages: totalPages, chunk: chunk, DEFAULT_PAGE_SIZE: DEFAULT_PAGE_SIZE }
