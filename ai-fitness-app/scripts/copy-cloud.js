const fs = require('fs')
const path = require('path')

const buildDir = path.resolve(__dirname, '../dist/build/mp-weixin')
const devDir = path.resolve(__dirname, '../dist/dev/mp-weixin')
const cloudSrcDir = path.resolve(__dirname, '../cloud/functions')
const cloudDistDir = path.resolve(devDir, 'cloudfunctions')

function copyDir(src, dest) {
  if (!fs.existsSync(src)) return
  fs.mkdirSync(dest, { recursive: true })
  for (const entry of fs.readdirSync(src, { withFileTypes: true })) {
    const srcPath = path.join(src, entry.name)
    const destPath = path.join(dest, entry.name)
    if (entry.isDirectory()) {
      copyDir(srcPath, destPath)
    } else {
      fs.copyFileSync(srcPath, destPath)
    }
  }
}

// Copy build output to dev directory
const dirsToSync = ['api', 'common', 'components', 'pages', 'store', 'utils']
const filesToSync = ['app.js', 'app.json', 'app.wxss', 'project.config.json']

for (const dir of dirsToSync) {
  copyDir(path.join(buildDir, dir), path.join(devDir, dir))
}
for (const file of filesToSync) {
  const src = path.join(buildDir, file)
  if (fs.existsSync(src)) fs.copyFileSync(src, path.join(devDir, file))
}

// Copy cloud functions
copyDir(cloudSrcDir, cloudDistDir)
console.log('Build output synced to dist/dev/mp-weixin/')
console.log('Cloud functions copied to dist/dev/mp-weixin/cloudfunctions/')
