/*
 * orders.js — order handling for Kaffeine Corner (a small café, Salt Lake).
 * Written in 2017 for the old till. ES5 only, because the till's browser was ancient.
 * The tablet app and the website both call this file now. It works. Mostly.
 */

var MENU = [
  { id: 'chai', name: 'Masala chai', price: 30, category: 'drinks' },
  { id: 'coffee', name: 'Filter coffee', price: 45, category: 'drinks' },
  { id: 'cold', name: 'Cold coffee', price: 90, category: 'drinks' },
  { id: 'water', name: 'Water (complimentary)', price: 0, category: 'drinks' },
  { id: 'toast', name: 'Butter toast', price: 40, category: 'food' },
  { id: 'sandwich', name: 'Veg club sandwich', price: 120, category: 'food' },
  { id: 'maggi', name: 'Cheese maggi', price: 80, category: 'food' },
  { id: 'cake', name: 'Chocolate cake slice', price: 110, category: 'dessert' },
  { id: 'cookie', name: 'Oat cookie', price: 35, category: 'dessert' }
];

var COUPONS = {
  STUDENT10: { type: 'percent', value: 10 },
  FLAT50: { type: 'flat', value: 50, minimum: 300 }
};

// tax and packing charge; dine-in orders pass { packing: 0 }
var DEFAULTS = { taxRate: 0.05, packing: 10 };

var stock = {};

function _resetStock() {
  stock = { chai: 50, coffee: 40, cold: 12, water: 999, toast: 20, sandwich: 8, maggi: 15, cake: 6, cookie: 30 };
}
_resetStock();

function findItem(id) {
  for (var i = 0; i < MENU.length; i++) {
    if (MENU[i].id == id) {
      return MENU[i];
    }
  }
  return null;
}

function Order(config) {
  this.config = config;
  this.lines = [];
  this.discount = 0;
  this.coupon = null;
  this.status = 'open';
}

Order.prototype.addItem = function (id, qty) {
  var item = findItem(id);
  if (!item || !item.price) {
    throw new Error('Unknown item: ' + id);
  }
  if (qty === undefined) {
    qty = 1;
  }
  for (var i = 0; i < this.lines.length; i++) {
    if (this.lines[i].id === id) {
      this.lines[i].qty = this.lines[i].qty + qty;
      return this;
    }
  }
  this.lines.push({ id: item.id, name: item.name, price: item.price, category: item.category, qty: qty });
  return this;
};

Order.prototype.removeItem = function (id) {
  var kept = [];
  for (var i = 0; i < this.lines.length; i++) {
    if (this.lines[i].id !== id) {
      kept.push(this.lines[i]);
    }
  }
  this.lines = kept;
  return this;
};

Order.prototype.subtotal = function () {
  var sum = 0;
  for (var i = 0; i < this.lines.length; i++) {
    sum = sum + this.lines[i].price * this.lines[i].qty;
  }
  return sum;
};

Order.prototype.total = function () {
  var afterDiscount = this.subtotal() - this.discount;
  if (afterDiscount < 0) {
    afterDiscount = 0;
  }
  var tax = Math.round(afterDiscount * this.config.taxRate * 100) / 100;
  return Math.round((afterDiscount + tax + this.config.packing) * 100) / 100;
};

function createOrder(opts) {
  var config = DEFAULTS;
  if (opts) {
    for (var key in opts) {
      config[key] = opts[key];
    }
  }
  return new Order(config);
}

// Pretend network call to the stock service: answers after a short delay.
function getStockLevel(id, callback) {
  setTimeout(function () {
    if (stock[id] === undefined) {
      callback(new Error('No stock record for ' + id));
    } else {
      callback(null, stock[id]);
    }
  }, 5);
}

// callback(err, levels) where levels[i] is the stock for ids[i]
function checkStock(ids, callback) {
  var levels = [];
  var pending = ids.length;
  var failed = false;
  if (pending === 0) {
    return callback(null, []);
  }
  for (var i = 0; i < ids.length; i++) {
    getStockLevel(ids[i], function (err, level) {
      if (failed) {
        return;
      }
      if (err) {
        failed = true;
        return callback(err);
      }
      levels[i] = level;
      pending = pending - 1;
      if (pending === 0) {
        callback(null, levels);
      }
    });
  }
}

// Pretend network call to the coupon service.
function applyCoupon(order, code, callback) {
  setTimeout(function () {
    var coupon = COUPONS[String(code).toUpperCase()];
    if (!coupon) {
      return callback(new Error('Invalid coupon: ' + code));
    }
    var subtotal = order.subtotal();
    if (coupon.minimum && subtotal < coupon.minimum) {
      return callback(new Error('Order must be at least ' + coupon.minimum + ' for ' + code));
    }
    if (coupon.type === 'percent') {
      order.discount = Math.round(subtotal * coupon.value) / 100;
    } else {
      order.discount = coupon.value;
    }
    order.coupon = String(code).toUpperCase();
    callback(null, order);
  }, 5);
}

// Checks stock for every line, reserves it, marks the order placed.
function placeOrder(order, callback) {
  if (order.lines.length === 0) {
    callback(new Error('Order is empty'));
  }
  var ids = [];
  for (var i = 0; i < order.lines.length; i++) {
    ids.push(order.lines[i].id);
  }
  checkStock(ids, function (err, levels) {
    if (err) {
      return callback(err);
    }
    for (var j = 0; j < order.lines.length; j++) {
      if (levels[j] < order.lines[j].qty) {
        return callback(new Error('Not enough ' + order.lines[j].name + ' (only ' + levels[j] + ' left)'));
      }
    }
    for (var k = 0; k < order.lines.length; k++) {
      stock[order.lines[k].id] = stock[order.lines[k].id] - order.lines[k].qty;
    }
    order.status = 'placed';
    order.placedAt = new Date().toISOString();
    callback(null, order);
  });
}

// { drinks: { qty, revenue }, food: {...}, dessert: {...} } across many orders
function summariseOrders(orders) {
  var summary = {};
  for (var i = 0; i < orders.length; i++) {
    var lines = orders[i].lines;
    for (var j = 0; j < lines.length; j++) {
      var cat = lines[j].category;
      if (!summary[cat]) {
        summary[cat] = { qty: 0, revenue: 0 };
      }
      summary[cat].qty = summary[cat].qty + lines[j].qty;
      summary[cat].revenue = summary[cat].revenue + lines[j].qty * lines[j].price;
    }
  }
  return summary;
}

// The n best sellers by quantity across many orders: [{ id, name, qty }]
function topItems(orders, n) {
  var counts = {};
  var names = {};
  for (var i = 0; i < orders.length; i++) {
    for (var j = 0; j < orders[i].lines.length; j++) {
      var line = orders[i].lines[j];
      counts[line.id] = (counts[line.id] || 0) + line.qty;
      names[line.id] = line.name;
    }
  }
  var list = [];
  for (var id in counts) {
    list.push({ id: id, name: names[id], qty: counts[id] });
  }
  list.sort(function (a, b) {
    if (b.qty !== a.qty) {
      return b.qty - a.qty;
    }
    return a.id < b.id ? -1 : 1;
  });
  return list.slice(0, n);
}

function formatReceipt(order) {
  var out = 'Kaffeine Corner\n';
  out = out + '----------------------------\n';
  for (var i = 0; i < order.lines.length; i++) {
    var l = order.lines[i];
    out = out + l.qty + ' x ' + l.name + '  Rs.' + (l.qty * l.price).toFixed(2) + '\n';
  }
  out = out + '----------------------------\n';
  out = out + 'Subtotal  Rs.' + order.subtotal().toFixed(2) + '\n';
  if (order.discount > 0) {
    out = out + 'Discount (' + order.coupon + ')  -Rs.' + order.discount.toFixed(2) + '\n';
  }
  out = out + 'Packing  Rs.' + order.config.packing.toFixed(2) + '\n';
  out = out + 'Total (incl. ' + order.config.taxRate * 100 + '% GST)  Rs.' + order.total().toFixed(2) + '\n';
  return out;
}

module.exports = {
  MENU: MENU,
  findItem: findItem,
  createOrder: createOrder,
  checkStock: checkStock,
  applyCoupon: applyCoupon,
  placeOrder: placeOrder,
  summariseOrders: summariseOrders,
  topItems: topItems,
  formatReceipt: formatReceipt,
  _resetStock: _resetStock
};
