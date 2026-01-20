import { createListResource } from 'frappe-ui'
import { sessionUser } from '../data/session'


export function getFriendListResource(){
    return createListResource({
  doctype: 'Friend Mapping',
  fields: [
    'b as friend',
    'b.full_name as full_name',
    'b.user_image as user_image',
    'b.first_name'
  ],
  filters: {
    a: sessionUser()
  },
  order_by: 'b',
  auto: true,
  cache: 'friend-list',
  onSuccess: (r) => {
    console.log('Friend list loaded:', r)
  }
})
}