
<template>
     <div class="row">
         <div class="col-xs-12 col-sm-8 col-md-8 col-lg-8" style="margin:auto;">
            <div class="row">
                 <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="text-align:center;padding:10px; font-size : 20px">
                    Sales Report
             </div>
            </div>
            <div class="row">
                <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12">
                        <q-table :rows-per-page-options="[0]" style="border-radius:  10px;"   :filter="filter" class="animate__animated animate__fadeIn shadow-1"  selection="multiple" :selected.sync="selected"  :data="allrecord_data" :columns="allrecord_column" row-key="id">
                            <template v-slot:top-right>
                                <q-input borderless dense debounce="300" v-model="filter" placeholder="Search">
                                      <template v-slot:append>
                                            <q-icon name="search" />
                                     </template>
                                 </q-input>
                             </template>
                            <template v-slot:body="props">
                                <q-tr :props="props" style="cursor :pointer ;">
                                   
                                    <q-td auto-width>
                                            <q-btn size="sm" color="primary" round dense @click="props.expand = !props.expand" :icon="props.expand ? 'visibility_off' : 'visibility'" />
                                    </q-td>
                                    <q-td key="id" :props="props">
                                            {{ props.row.id }}
                                    </q-td> 
                                </q-tr>
                                 <q-tr v-show="props.expand" :props="props">
                                      <q-td colspan="100%">
                                                        slots here
                                        </q-td>
                                </q-tr>
                             </template>
                        </q-table>
                        
                </div>
            </div>

             

         </div>
     </div>
</template>
<script>
export default {
    name: "salesReport",
    data() {
        return {
           filter : '',
           allrecord_column: [{ name: "id", label: "Action", field: "id" ,sortable: true,  align: "right"},]
           
        }
    },

}
</script>
<style lang="scss" >
</style>