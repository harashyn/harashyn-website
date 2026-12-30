import {defineCliConfig} from 'sanity/cli'

export default defineCliConfig({
  api: {projectId: '2or1gk71', dataset: 'production'},
  deployment: {autoUpdates: false},
})
