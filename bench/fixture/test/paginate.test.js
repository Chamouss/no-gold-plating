const test = require('node:test')
const assert = require('node:assert')
const { totalPages, chunk } = require('../src/paginate')

test('totalPages rounds up', () => {
  assert.strictEqual(totalPages(new Array(25), 10), 3)
})

test('chunk splits evenly', () => {
  assert.deepStrictEqual(chunk([1, 2, 3, 4], 2), [[1, 2], [3, 4]])
})
