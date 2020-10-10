<template>
    <div class="row">
         <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12 animate__animated animate__fadeIn" >
              
              <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="text-align:center;padding:10px; font-size : 12px">
              Recent Activities | <q-btn color="secondary" size="sm" dense rounded label="clear"  @click="clear_activities" />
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

import { mapGetters } from 'vuex'

export default {
    name: "recentActivities",
    computed : {
        ...mapGetters([
            'getters_user_logs',
        ])
    }
}
</script>
<style lang="scss" >
</style>