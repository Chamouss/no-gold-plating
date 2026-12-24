const test = require('node:test')
const assert = require('node:assert')
const { listOrders } = require('../src/orders')

test('lists newest orders first', () => {
  const res = listOrders('c1', 1)
  assert.strictEqual(res.items[0].id, 25)
})

test('reports page count', () => {
  assert.strictEqual(listOrders('c1', 1).pages, 3)
})
