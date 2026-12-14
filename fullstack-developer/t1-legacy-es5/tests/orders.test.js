/*
 * The provided test suite. Two tests fail on purpose as the code is handed to you;
 * each points at a bug. Two more bugs are not covered here — find them by reading.
 * Every test in this file must pass at the end, unchanged.
 */
import {
  findItem, createOrder, checkStock, applyCoupon, placeOrder,
  summariseOrders, topItems, formatReceipt, _resetStock,
} from '../src/orders.js';

beforeEach(() => _resetStock());

function sampleOrder() {
  return createOrder().addItem('chai', 2).addItem('sandwich');
}

test('findItem finds a menu item by id', () => {
  expect(findItem('chai').name).toBe('Masala chai');
  expect(findItem('nope')).toBeNull();
});

test('adding the same item twice merges the quantity', () => {
  const order = createOrder().addItem('cookie').addItem('cookie', 2);
  expect(order.lines).toHaveLength(1);
  expect(order.lines[0].qty).toBe(3);
});

test('removeItem drops the line', () => {
  const order = sampleOrder().removeItem('chai');
  expect(order.lines.map((l) => l.id)).toEqual(['sandwich']);
});

test('total adds 5% GST and the packing charge', () => {
  const order = sampleOrder();
  expect(order.subtotal()).toBe(180);
  expect(order.total()).toBe(199); // 180 + 9 GST + 10 packing
});

test('unknown items are rejected', () => {
  expect(() => createOrder().addItem('biryani')).toThrow('Unknown item');
});

test('complimentary items can be added at zero cost', () => {
  const order = sampleOrder().addItem('water', 2);
  expect(order.lines.find((l) => l.id === 'water').price).toBe(0);
  expect(order.total()).toBe(199);
});

test('checkStock returns the level for each id, in order', (done) => {
  checkStock(['cake', 'chai', 'sandwich'], (err, levels) => {
    try {
      expect(err).toBeNull();
      expect(levels).toEqual([6, 50, 8]);
      done();
    } catch (e) { done(e); }
  });
});

test('checkStock reports an id with no stock record', (done) => {
  checkStock(['chai', 'samosa'], (err) => {
    try {
      expect(err.message).toMatch('samosa');
      done();
    } catch (e) { done(e); }
  });
});

test('STUDENT10 takes 10% off before tax', (done) => {
  applyCoupon(sampleOrder(), 'student10', (err, order) => {
    try {
      expect(err).toBeNull();
      expect(order.discount).toBe(18);
      expect(order.total()).toBe(180.1); // 162 + 8.10 GST + 10 packing
      done();
    } catch (e) { done(e); }
  });
});

test('FLAT50 needs a minimum order', (done) => {
  applyCoupon(sampleOrder(), 'FLAT50', (err) => {
    try {
      expect(err.message).toMatch('at least 300');
      done();
    } catch (e) { done(e); }
  });
});

test('an invalid coupon is an error', (done) => {
  applyCoupon(sampleOrder(), 'FREEFOOD', (err) => {
    try {
      expect(err.message).toMatch('Invalid coupon');
      done();
    } catch (e) { done(e); }
  });
});

test('placeOrder marks the order placed', (done) => {
  placeOrder(createOrder().addItem('cake', 2), (err, order) => {
    try {
      expect(err).toBeNull();
      expect(order.status).toBe('placed');
      expect(typeof order.placedAt).toBe('string');
      done();
    } catch (e) { done(e); }
  });
});

test('summariseOrders totals quantity and revenue per category', () => {
  const a = sampleOrder();
  const b = createOrder().addItem('cake').addItem('coffee', 2);
  expect(summariseOrders([a, b])).toEqual({
    drinks: { qty: 4, revenue: 150 },
    food: { qty: 1, revenue: 120 },
    dessert: { qty: 1, revenue: 110 },
  });
});

test('topItems ranks by quantity, then by id', () => {
  const a = sampleOrder();
  const b = createOrder().addItem('coffee', 2).addItem('cookie', 2);
  expect(topItems([a, b], 3).map((x) => x.id)).toEqual(['chai', 'coffee', 'cookie']);
});

test('formatReceipt prints the lines and the total', () => {
  const text = formatReceipt(sampleOrder());
  expect(text).toContain('2 x Masala chai  Rs.60.00');
  expect(text).toContain('Total (incl. 5% GST)  Rs.199.00');
});
