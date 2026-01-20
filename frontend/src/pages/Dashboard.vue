 <template>
  <div class="mx-4 my-2">
    <Heading heading="Your friends" />
    <div v-if="friends.length">
      <ol class="flex flex-col space-y-3 mt-2">
        <li
          v-for="friend in friends"
          :key="friend.full_name"
          class="flex items-center space-x-3"
        >
          <!-- Avatar -->
          <Avatar
            size="lg"
            shape="circle"
            :image="friend.user_image || null"
            :label="getStatusIntials(friend.full_name)"
          />

          <!-- Name -->
          <div class="text-gray-800 font-medium">
            {{ friend.full_name }}
          </div>
        </li>
      </ol>
    </div>

    <div class="mt-4">
      <Button
        variant="solid"
        theme="green"
        route = '/new-expense'
      >
        + Add Expense
      </Button>
    </div>
      <Heading heading="Your friends" />
   

      <div v-if="summaryResource.loading">
          <LoadingText />
      </div>
      <div v-else-if="summaryResource.data">
         <ul>
          <li :key="friend" v-for="details , friend in summaryResource.data">
            <div v-if="details.type==='to_send'">
              You Owe {{ details.full_name }} ₹{{ details.net_amount }}
            </div>
          <div v-if="details.type==='to_receive'">
              {{ details.full_name }} owes you ₹{{ details.net_amount }}
        </div>

          </li>
     
        </ul>
          <div class="mt-4">
      <Button
      @click = 'showSettleDialog = true'
        variant="solid"
        theme="green"
        
      >
        Settle Up
      </Button>
      <Dialog v-model='showSettleDialog' :options="{
              'title' : 'Settle expense',
              
      }">
      
    
    
    </Dialog>
    </div>
    
      </div>
  </div>
</template>

<script setup>
import {   Avatar, createListResource, Button, createResource, LoadingText ,Dialog, Dialogs} from 'frappe-ui'
import { sessionUser } from '../data/session'
import { computed , inject } from 'vue'
import Heading from '../components/Heading.vue'

const showSettleDialog = ref(false)

// const friendResource = createListResource({
//   doctype: 'Friend Mapping',
//   fields: [
//     'b as friend',
//     'b.full_name as full_name',
//     'b.user_image as user_image',
//     'b.first_name'
//   ],
//   filters: { a: sessionUser() },
//   order_by: 'b',
//   auto: true
// })

// const friends = computed(() => friendResource.list.data || [])
const friends = inject ('friends')
function getStatusIntials(fullname = '') {
  return fullname
    .split(' ')
    .filter(Boolean)
    .map(r => r[0].toUpperCase())
    .join('')
}

const summaryResource = createResource({
   url : 'split.split.utils.get_summary_for_session_user',
   auto:true,
   onSuccess(d){
    console.log(d)
  },
})



// async function test(){
//   await console.log(summaryResource)
// }
</script>
