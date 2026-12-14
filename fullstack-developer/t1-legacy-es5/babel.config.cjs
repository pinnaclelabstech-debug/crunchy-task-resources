// Lets the tests use `import` whether src/ is CommonJS (as handed to you) or ES modules (after you modernise it).
module.exports = { presets: [['@babel/preset-env', { targets: { node: 'current' } }]] };
