var paginate = require('./paginate')

function weeklyBatches(orders) {
  return paginate.chunk(orders, 7)
}

module.exports = { weeklyBatches: weeklyBatches }
