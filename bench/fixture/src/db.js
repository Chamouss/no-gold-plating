// in-memory fake database for local dev and tests
const orders = []
for (let i = 1; i <= 25; i++) {
  orders.push({ id: i, customerId: 'c1', total: i * 3, createdAt: i })
}

function ordersFor(customerId) {
  return orders.filter(o => o.customerId == customerId)
}

module.exports = { ordersFor }
