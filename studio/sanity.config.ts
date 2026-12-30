import {defineConfig} from 'sanity'
import {structureTool} from 'sanity/structure'
import {types} from './schema'
import {startTool} from './start'

const CASES = [
  ['case-rover', 'Rover ERP'],
  ['case-ai-decision', 'AI Decision Platform'],
  ['case-ar-commerce', 'AR Commerce'],
  ['case-ai-studio', 'AI Studio'],
]

export default defineConfig({
  title: 'Harashyn & Partners',
  projectId: '2or1gk71',
  dataset: 'production',
  plugins: [
    structureTool({
      title: 'Content',
      structure: (S) =>
        S.list()
          .title('Website')
          .items([
            ...CASES.map(([id, title]) => S.listItem().id(id).title(title).child(S.document().schemaType('caseStudy').documentId(id).title(title))),
            S.divider(),
            S.listItem().id('recommendations').title('Recommendations').child(S.document().schemaType('recommendations').documentId('recommendations')),
          ]),
    }),
  ],
  tools: (prev) => [startTool, ...prev],
  schema: {types, templates: []},
  document: {
    // the site has a fixed set of pages, so documents are edited, not added or removed
    newDocumentOptions: () => [],
    actions: (prev) => prev.filter(({action}) => !['delete', 'duplicate', 'unpublish'].includes(action || '')),
  },
})
