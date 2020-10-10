module.exports = {
  assetsDir : 'static/',
  outputDir : '../BACKEND/myapp/templates',
  pluginOptions: {
    quasar: {
      importStrategy: 'kebab',
      rtlSupport: false
    }
  },
  transpileDependencies: [
    'quasar'
  ]
}
