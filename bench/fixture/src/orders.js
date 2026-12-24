const { getPage, totalPages } = require('./paginate')

const db = require('./db')

function listOrders(customerId, page) {
  const all = db.ordersFor(customerId)
  const sorted = all.sort(function (a, b) { return b.createdAt - a.createdAt })
  return {
    page: page,
    pages: totalPages(sorted),
    items: getPage(sorted, page),
  }
}

module.exports = { listOrders }
