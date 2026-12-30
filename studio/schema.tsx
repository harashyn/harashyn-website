import {defineArrayMember, defineField, defineType} from 'sanity'

const SITE = 'https://harashyn.com/assets/'
const picture = (file?: string) => (file ? <img src={SITE + file} alt="" style={{objectFit: 'cover'}} /> : undefined)
const image = (name: string, title: string, description: string) =>
  defineField({name, title, description, type: 'image', options: {accept: 'image/png,image/jpeg,image/webp'}})

const pair = defineType({
  name: 'pair',
  title: 'Line',
  type: 'object',
  fields: [
    defineField({name: 'label', type: 'string', validation: (r) => r.required()}),
    defineField({name: 'value', type: 'text', rows: 2, validation: (r) => r.required()}),
  ],
  preview: {select: {title: 'label', subtitle: 'value'}},
})

const pairs = (name: string, title: string, description: string, min: number, max: number, group: string) =>
  defineField({
    name, title, description, group,
    type: 'array',
    of: [defineArrayMember({type: 'pair'})],
    validation: (r) => r.min(min).max(max),
  })

const figure = defineType({
  name: 'figure',
  title: 'Picture',
  type: 'object',
  fields: [
    defineField({name: 'file', type: 'string', readOnly: true, hidden: true}),
    image('image', 'New picture', 'Leave empty to keep the picture that is on the site now.'),
    defineField({name: 'alt', title: 'Description for screen readers', type: 'string', validation: (r) => r.required()}),
    defineField({name: 'caption', type: 'string', validation: (r) => r.required()}),
  ],
  validation: (r) => r.custom((v: any) => (!v || v.file || v.image?.asset ? true : 'Add a picture')),
  preview: {
    select: {title: 'caption', image: 'image', file: 'file'},
    prepare: ({title, image, file}: any) => ({title, media: image?.asset ? image : picture(file)}),
  },
})

const caseStudy = defineType({
  name: 'caseStudy',
  title: 'Case study',
  type: 'document',
  groups: [
    {name: 'card', title: 'Card and top', default: true},
    {name: 'page', title: 'Page'},
    {name: 'search', title: 'Google'},
  ],
  fields: [
    defineField({name: 'name', type: 'string', group: 'card', validation: (r) => r.required().max(40)}),
    defineField({name: 'category', type: 'string', group: 'card', description: 'The filter on the Case Study page.', options: {list: ['Enterprise', 'AI', 'Digital product'], layout: 'radio'}, validation: (r) => r.required()}),
    defineField({name: 'context', type: 'string', group: 'card', description: 'Shown next to the category, for example "Founder experience".'}),
    defineField({name: 'summary', title: 'Text on the card', type: 'text', rows: 2, group: 'card', validation: (r) => r.required().max(140)}),
    defineField({name: 'coverFile', type: 'string', readOnly: true, hidden: true}),
    {...image('image', 'New cover picture', 'Leave empty to keep the cover that is on the site now.'), group: 'card'},
    defineField({name: 'imageAlt', title: 'Cover description for screen readers', type: 'string', group: 'card', validation: (r) => r.required()}),
    pairs('metrics', 'Results', 'Two or three numbers. The card shows the first two.', 2, 3, 'card'),
    defineField({name: 'metricsNote', title: 'Note under the results', type: 'string', group: 'card', description: 'Says where the numbers come from.', validation: (r) => r.required()}),
    defineField({name: 'headline', title: 'Line under the page title', type: 'string', group: 'page', validation: (r) => r.required()}),
    pairs('overview', 'Project overview', '', 2, 8, 'page'),
    defineField({name: 'challengeTitle', title: 'Challenge: heading', type: 'string', group: 'page', validation: (r) => r.required()}),
    defineField({name: 'challenge', title: 'Challenge: paragraphs', type: 'array', of: [{type: 'text', rows: 4}], group: 'page', validation: (r) => r.min(1).max(4)}),
    defineField({name: 'figures', title: 'Design exploration', type: 'array', of: [defineArrayMember({type: 'figure'})], group: 'page', hidden: ({document}) => (document?._id || '').endsWith('case-ai-decision'), validation: (r) => r.max(2)}),
    defineField({name: 'decisionsTitle', title: 'Answers: heading', type: 'string', group: 'page', validation: (r) => r.required()}),
    pairs('decisions', 'Answers', '', 1, 8, 'page'),
    defineField({name: 'seoTitle', title: 'Title in Google', type: 'string', group: 'search', description: 'Up to 60 characters, without the company name.', validation: (r) => r.required().max(60)}),
    defineField({name: 'seoDescription', title: 'Description in Google', type: 'text', rows: 3, group: 'search', description: '110 to 160 characters. If you change the results, check the numbers here too.', validation: (r) => r.required().min(110).max(160)}),
  ],
  preview: {
    select: {title: 'name', subtitle: 'summary', image: 'image', file: 'coverFile'},
    prepare: ({title, subtitle, image, file}: any) => ({title, subtitle, media: image?.asset ? image : picture(file)}),
  },
})

const recommendation = defineType({
  name: 'recommendation',
  title: 'Recommendation',
  type: 'object',
  fields: [
    defineField({name: 'person', type: 'string', readOnly: true, hidden: true}),
    defineField({name: 'quote', type: 'text', rows: 4, description: 'Without quotation marks, the site adds them.', validation: (r) => r.required().max(260)}),
    defineField({name: 'name', type: 'string', validation: (r) => r.required()}),
    defineField({name: 'role', type: 'string', validation: (r) => r.required()}),
    defineField({name: 'company', type: 'string', validation: (r) => r.required()}),
    image('photo', 'New photo', 'Square works best. Leave empty to keep the current photo. A new person without a photo gets initials.'),
    image('logo', 'New company logo', 'Leave empty to keep the current logo. A new company without a logo gets its name in text.'),
  ],
  preview: {
    select: {title: 'name', subtitle: 'company', photo: 'photo', person: 'person'},
    prepare: ({title, subtitle, photo, person}: any) => ({title, subtitle, media: photo?.asset ? photo : picture(person && person + '.webp')}),
  },
})

const recommendations = defineType({
  name: 'recommendations',
  title: 'Recommendations',
  type: 'document',
  fields: [
    defineField({name: 'items', title: 'Recommendations', description: 'Drag to change the order. The dataset is public, so add only what may appear on the site.', type: 'array', of: [defineArrayMember({type: 'recommendation'})], validation: (r) => r.min(1).unique()}),
  ],
  preview: {prepare: () => ({title: 'Recommendations'})},
})

export const types = [pair, figure, caseStudy, recommendation, recommendations]
