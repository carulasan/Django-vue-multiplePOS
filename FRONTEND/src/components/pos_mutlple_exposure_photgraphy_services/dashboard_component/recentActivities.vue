<template>
    <div class="row">
         <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12 animate__animated animate__fadeIn" >
              
              <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="text-align:center;padding:10px; font-size : 12px">
                    Recent Activities | <q-btn color="secondary" size="sm" dense rounded label="clear"  @click="clear_activities(getters_user_logs)" />
              </div>
              
                  <div    style="width : 100% ; border-radius:  10px; padding : 20px ;height : 300px ; overflow-y: scroll; ">
                       
                             <q-item dense  style="margin:10px" v-for="(item,index) in getters_user_logs" :key="index">
                                 <q-item-section top avatar>
                                         <q-avatar   size="md" flat class="shadow-1" text-color="primary"  icon="check" />
                                 </q-item-section>
                                 <q-item-section>
                                          <q-item-label class="descrip_dash">{{ item.description }}</q-item-label>
                                  </q-item-section>
                                  <q-item-section side top>
                                       
                                           <q-item-label caption ></q-item-label>
                                   </q-item-section>
                             </q-item>
                             
                </div>
               
            </div>
    </div>
</template>
<script>

import { mapGetters,mapState,mapActions } from 'vuex'
import axios from 'axios'
export default {
    name: "recentActivities",
    data : () => ({
        counter : 0,
    }),
    computed : {
        ...mapGetters([
            'getters_user_logs',
        ]),
        ...mapState([
            'global_hostname',
            'config'
        ])
    },
    methods : {
        ...mapActions(
            ['actions_get_user_logs']
        ),
        async delete_activity(id){
            await axios.delete(`${this.global_hostname}/api/userLogs/${id}/`,this.config)

        },
         async clear_activities(data){
                this.counter  =  data.length
             
             this.$q.loading.show({message : `Deleting.....${this.counter}`})
                
             
            for (let index = 0; index < data.length; index++) {
                const element = data[index];
                await this.delete_activity(element.id)
                 this.counter = this.counter - 1
                if (index == data.length  - 1) {
                    this.$q.notify({ //put dollor sign(q)
                         message: `Recent Activities Successfully Cleared!`,
                         timeout: 3000, // in milliseconds; 0 means no timeout
                        color: 'green',
                        textColor: 'white', // if default 'white' doesn't fit
                        icon: 'check', //or  avatar: 'statics/boy-avatar.png',
                        position: 'top-right', // 'top', 'left', 'bottom-left' etc.
                    })
                    this.actions_get_user_logs()
                    this.$q.loading.hide()
                    
                }
                
            }
        },

    }

}
</script>
<style lang="scss" >
</style>