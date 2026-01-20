    <template>
    <Heading heading='New Expense1' >
    <template #actions>
            <Button :loading="expenseListResourse.insert.loading" @click="saveExpense">Save</Button>
    </template>

    </Heading>
        <div class='space-y-4'>
            <div>
                <ErrorMessage :message="expenseListResourse.insert.error" />

            </div>
            <FormControl v-model="expenseDetails.description" label = 'Description' type = 'text' placeholder = "Pizza from Zomato"/>


                
            <FormControl v-model="expenseDetails.amount" label = 'Amount' type = 'number' placeholder = 0 />
    
                    
            <FormControl v-model="expenseDetails.date" label = 'Date' type = 'date'/>
    
        </div>
        <div class= 'pt-4 text-grey-900 font-semibold text-lg'>
            Paid by <Button variant='outline'>You</Button> and split 
        
            <Dropdown
                :options="[
                    {
                        label:'Equally',
                        onClick :()=>{
                            expenseDetails.split_method = 'Equally'
                        }
                    },
                        {
                    label:'Manually',
                    onClick :()=>{
                        expenseDetails.split_method = 'Manually'
                        
                    }
                }
                ]"
                :button ="{
                    label:expenseDetails.split_method,
                    variant:'outline'
                }" />
    
    </div>
    <div>
        <h3 class='mb-2'>
            Split with:
        </h3> 
        <Autocomplete  
        :multiple = true
        v-model = "expenseDetails.select_friends"
        placeholder='Select Friends'
            :options="friendAutoCompleteOptions"
        />
    </div>    
        </template>
        
    <script setup>
        import { sessionUser } from '../data/session'
        import  dayjs  from 'dayjs';
        import {ref,watch,inject,computed,reactive} from "vue"
        import Heading from '../components/Heading.vue'
        import {Dropdown ,FormControl , Autocomplete, createListResource,ErrorMessage} from "frappe-ui";
        import { useRouter } from 'vue-router';
        const router = useRouter()
        const friends = inject('friends')
        window.dayjs = dayjs
        // const splitMethod = ref("Equally")

        const today = dayjs().format('YYYY-MM-DD')
        const expenseDetails = reactive({
            description:'',
            amount:0,
            date:today,
            currency:'INR',
            split_method:'Equally',
            select_friends:[  {
                label:'you',
                value:sessionUser()
            }]
        })
            
        watch(expenseDetails,()=>{
            console.log(expenseDetails)
        })
        const friendAutoCompleteOptions = computed(()=>{
        const options =  friends.value.map(f =>({
            label:f.full_name,
            value:f.friend,
            image: f.user_image
        }))
        options.push({
            label : 'Me ',
            value: sessionUser(),

        })
        return options;
        })
        const expenseListResourse =  createListResource({
            doctype:'Expense Entry',
            
        })
        function saveExpense(){
            expenseListResourse.insert.submit({
                ...expenseDetails,
                paid:sessionUser(),
                split : expenseDetails.select_friends.map((f)=>({
                    user :f.value,
                    
                }))


            
            }
           
        ,
         {
            onSuccess() {
             router.replace({name:'Dashboard'})   
            }
        }
        )
        }
        
</script>
