<template>
     <div class="row "  style="">
         <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="text-align:center;padding:10px; font-size : 20px">
            Bellow 11 Items
                </div>
                
         <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12 shadow-1"  style="border-radius:  10px;">
                
                <q-item dense  style="margin:auto; margin-bottom : 5px; " :key="index" v-for="(item,index) in getters_get_lowest_stockes">
                    <q-item-section top avatar>
                            <q-avatar  color="grey" size="md" class="shadow-1" text-color="white" icon="info" />
                    </q-item-section>
                    <q-item-section>
                             <div>{{ item.productName }}</div>
                     </q-item-section>
                     <q-item-section side >
                            <q-item-label caption>Stocks :  <q-badge color="red" class="shadow-5" style="cursor:pointer;" @click="update_stocks(item)"    >{{ item.stocks }} {{ item.unit }}</q-badge>  </q-item-label>
                             
                      </q-item-section>
                </q-item>
            
                
         </div>

         <q-dialog v-model="dialog_update_stocks" persistent>
        <q-card>
            <q-bar dark class="bg-primary text-white">
                <q-btn dense  round icon="close" v-close-popup size="8.5px" color="red" />
               
                <div class="col text-center text-weight-bold">
                   Update Stocks : <q-badge color="secondary" :label="update_stocks_item.productName" />
                </div>
            </q-bar>
            <div class="row" style="padding : 10px">
                <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12">
                     
                    <q-input v-model="update_stocks_item.stocks" dense type="text" label="Current Stocks" hint="Please update stocks - (Real number required)" />
                     
                </div>
                <q-btn color="primary"  label="update" @click="update_stocker_function(update_stocks_item)" />
            </div>
           
        </q-card>
    </q-dialog>


     </div>
</template>
<script>

import { mapGetters } from 'vuex';
import { mapState } from 'vuex';

import { mapActions } from 'vuex';
import axios from "axios";

export default {
    name: "lowestStocks",
    data (){
        return {
                dialog_update_stocks : false,
                update_stocks_item : {},

        }
    },
   computed: {
         ...mapState([
            'productListItems',
            'global_hostname',
            'config'
        ]),
        ...mapGetters([
            'getters_products',
            'getters_get_lowest_stockes',
        ])
    },
    methods: {
       
        ...mapActions([
            'get_supplier_information', //also supports payload `this.nameOfAction(amount)` 
        ]),
       update_stocker_function(item){
            this.update_product(item)

        },
        update_stocks(item){
            this.update_stocks_item = item
            this.dialog_update_stocks = true

        },
        update_product (item){
            var payload = item
            axios.put(`${this.global_hostname}/api/Product/${payload.id}/`,payload,this.config)
            .then(()=> {    
                    this.$q.notify({ //put dollor sign(q)
                         message: `Successfully Save!`,
                         timeout: 3000, // in milliseconds; 0 means no timeout
                        color: 'green',
                        textColor: 'white', // if default 'white' doesn't fit
                        icon: 'check', //or  avatar: 'statics/boy-avatar.png',
                        position: 'top-right', // 'top', 'left', 'bottom-left' etc.
                    })
                    this.dialog_update_stocks = false
                    this.get_supplier_information()
                    
            })
            .catch(err => {
                console.log(err); 
                this.$q.notify({ //put dollor sign(q)
                     message: `Error !`,
                     timeout: 3000, // in milliseconds; 0 means no timeout
                    color: 'red',
                    textColor: 'white', // if default 'white' doesn't fit
                    icon: 'error', //or  avatar: 'statics/boy-avatar.png',
                    position: 'top-right', // 'top', 'left', 'bottom-left' etc.
                })
                
            })
        },


    },
    mounted () {
      
    },
}
</script>
<style lang="scss" >
</style>