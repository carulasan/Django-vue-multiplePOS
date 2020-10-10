<template>
    <div class="row" style="margin:auto;  padding : 10px;">
         <q-breadcrumbs>
                    <q-breadcrumbs-el  label="Enventory" icon="pending_actions" />
                    <q-breadcrumbs-el label="" />
                    
                </q-breadcrumbs>
           <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="margin:auto; ">
               
                <div class="row" style="margin:auto; ">
                     <div class="col-xs-12 col-sm-4 col-md-3 col-lg-2" style="padding : 10px ; ">

                        <lowestStocks  />

                     </div>
                     <div class="col-xs-12 col-sm-8 col-md-9 col-lg-8" style="padding : 10px">
                         <div class="row">
                             <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12">
                                    <catogoryAndProductStocks />
                             </div>
                         </div>
                     </div>
                </div>
               
            </div>
          
                   
               
          

    </div>
</template>
<script>

import  lowestStocks  from '../../components/makubizz/reportComponents/lowestStocks.vue'
import  catogoryAndProductStocks  from '../../components/makubizz/reportComponents/categoryAndProductStocks.vue'


export default {
    name: "inventory",
    components : {
        lowestStocks,
        catogoryAndProductStocks
    },
    mounted () {
        
    },
}
</script>
<style lang="scss" >
</style>