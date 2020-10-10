<template>

     <div class="print_supply" style="font-family: 'Montserrat', sans-serif;">
        
        <table style="width: 150px; font-size:7px">
        <tbody>
             <tr>
            <td style="width: 271px; text-align: center;">&nbsp; ***Test Print*** </td>
        </tr>
             <tr>
            <td style="width: 271px; text-align: center; font-weight: bold;">{{ companyInformation[0].companyName }}</td>
        </tr>
        <tr>
            <td style="width: 271px; text-align: center; font-weight: bold;"></td>
        </tr>
       
        </tbody>
        </table>


     </div>
</template>



<script>
import { mapState } from 'vuex'


export default {
    name : '',
    computed : {
          ...mapState([
            'companyInformation',
        ])
      
    },
    data (){
        return {

        }
    }
}


</script>
<style lang="scss" >
.print_supply{
     display: none;
}
@media print {
    .print{
            font-family: 'Montserrat', sans-serif;
    }
     
}
</style>